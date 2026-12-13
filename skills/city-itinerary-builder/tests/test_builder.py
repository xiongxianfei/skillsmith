"""Focused contract tests for the portable itinerary builder.

From skills/city-itinerary-builder, run python -m unittest discover -s tests -v.
"""
import copy
import importlib.util
import json
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('build_trip_materials', ROOT / 'scripts' / 'build_trip_materials.py')
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)
SAMPLE = json.loads((ROOT / 'assets' / 'samarkand_itinerary_example.json').read_text(encoding='utf-8'))


class TripMaterialsTest(unittest.TestCase):
    def sample(self):
        return copy.deepcopy(SAMPLE)

    def test_unlocated_places_do_not_become_pins_or_routes(self):
        with tempfile.TemporaryDirectory() as td:
            counts = module.render(self.sample(), pathlib.Path(td))
            self.assertEqual(counts, (2, 0, 2, 0))
            features = json.loads((pathlib.Path(td) / 'selected_places.geojson').read_text(encoding='utf-8'))['features']
            self.assertEqual(features, [])
            self.assertIn('location not verified', (pathlib.Path(td) / 'navigation.md').read_text(encoding='utf-8'))

    def test_verified_coordinate_maps_once(self):
        trip = self.sample()
        for index, place in enumerate(trip['places']):
            place.update(latitude=40.0 + index, longitude=65.0 + index,
                         location_status='verified', location_source_url='https://example.org/verified', location_verified_at='2026-11-01')
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(module.render(trip, pathlib.Path(td)), (2, 2, 0, 0))
            geo = json.loads((pathlib.Path(td) / 'selected_places.geojson').read_text(encoding='utf-8'))
            self.assertEqual(geo['features'][0]['geometry']['coordinates'], [65.0, 40.0])
            self.assertEqual(len(geo['features']), 2)
            self.assertIn('api=1&destination=', (pathlib.Path(td) / 'navigation.md').read_text(encoding='utf-8'))

    def test_rejects_overlapping_blocks(self):
        trip = self.sample()
        trip['days'][0]['blocks'][1]['start'] = '10:00'
        with self.assertRaisesRegex(ValueError, 'overlapping'):
            module.verify(trip)

    def test_rejects_unsourced_route_metrics(self):
        trip = self.sample()
        trip['legs'][0]['duration_minutes'] = 10
        with self.assertRaisesRegex(ValueError, 'require source_url'):
            module.verify(trip)

    def test_rejects_journey_longer_than_gap(self):
        trip = self.sample()
        trip['legs'][0].update(duration_minutes=70, source_url='https://example.org/routing', verified_at='2026-11-01')
        with self.assertRaisesRegex(ValueError, 'exceeds time'):
            module.verify(trip)

    def test_transfer_needs_one_uninterrupted_window(self):
        trip = self.sample()
        leg = trip['legs'][0]
        leg.update(duration_minutes=55, source_url='https://example.org/route', verified_at='2026-11-01')
        # The original 10:30–11:30 gap now has 25 and 30 free minutes.
        trip['days'][0]['blocks'].insert(1, {
            'block_id': 'fixed', 'title': 'Appointment', 'kind': 'appointment',
            'start': '10:55', 'end': '11:00', 'booking_status': 'confirmed',
        })
        with self.assertRaisesRegex(ValueError, 'exceeds time'):
            module.verify(trip)
        leg['duration_minutes'] = 30
        module.verify(trip)

    def transition_trip(self, date, duration):
        trip = self.sample()
        trip['trip'].update(timezone='Europe/London', start_date=date, end_date=date)
        day = trip['days'][0]
        day['date'] = date
        day['blocks'][0].update(start='00:15', end='00:45')
        day['blocks'][1].update(start='02:15', end='03:15')
        trip['legs'][0].update(duration_minutes=duration, source_url='https://example.org/route',
                               verified_at=date)
        return trip

    def test_transfer_uses_elapsed_minutes_across_clock_change(self):
        for date, elapsed in [('2026-03-29', 30), ('2026-10-25', 150)]:
            with self.subTest(date=date):
                trip = self.transition_trip(date, elapsed)
                module.verify(trip)
                trip['legs'][0]['duration_minutes'] += 1
                with self.assertRaisesRegex(ValueError, 'exceeds time'):
                    module.verify(trip)

    def test_v1_wall_times_must_identify_one_instant(self):
        for date, problem in [('2026-03-29', 'nonexistent'), ('2026-10-25', 'ambiguous')]:
            with self.subTest(date=date):
                trip = self.transition_trip(date, 1)
                trip['days'][0]['blocks'][0]['end'] = '01:15'
                with self.assertRaisesRegex(ValueError, problem):
                    module.verify(trip)

    def test_sourced_geometry_is_retained_not_invented(self):
        trip = self.sample()
        trip['legs'][0].update(duration_minutes=35, source_url='https://example.org/routing',
            verified_at='2026-11-01', route_geometry={'type':'LineString','coordinates':[[65,40],[65.01,40.01]]})
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(module.render(trip,pathlib.Path(td)), (2,0,2,1))
            geom = json.loads((pathlib.Path(td)/'verified_routes.geojson').read_text(encoding='utf-8'))['features'][0]['geometry']
            self.assertEqual(geom,trip['legs'][0]['route_geometry'])

    def test_location_marked_verified_needs_source(self):
        trip = self.sample()
        trip['places'][0].update(location_status='verified',latitude=39.0,longitude=67.0)
        with self.assertRaisesRegex(ValueError, 'requires coordinates and sourced'):
            module.verify(trip)

    def test_rejects_unsupported_block_booking_status(self):
        trip = self.sample()
        trip['days'][0]['blocks'][0]['booking_status']='booked'
        with self.assertRaisesRegex(ValueError,'unsupported booking_status'):
            module.verify(trip)

    def test_trip_status_cannot_claim_a_booking(self):
        trip = self.sample()
        trip['trip']['status'] = 'booked'
        with self.assertRaisesRegex(ValueError, r'trip\.status'):
            module.verify(trip)


if __name__=='__main__':
    unittest.main()
