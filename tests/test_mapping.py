import unittest

import pandas as pd

from utils.mapping import variables


class TestVariables(unittest.TestCase):
    def test_wave_stations(self):
        stations = pd.DataFrame({
            'Variable_Names': [
                'downwelling_shortwave_flux_in_air',
                'downwelling_longwave_flux_in_air',
                'sea_surface_wave_significant_height',
                'downwelling_shortwave_flux_in_air, dominant_wave_period',
                'wave_height',
                None,
            ]
        })
        inventory = variables(pd.DataFrame(index=stations.index), stations)

        self.assertEqual(inventory['Waves'].tolist(), ['', '', 'X', 'X', 'X', ''])
        self.assertEqual(inventory['Solar_radn'].tolist(), ['X', '', '', 'X', '', ''])
