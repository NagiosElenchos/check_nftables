import subprocess
from typing import Tuple

from elenchos.nagios.IncludeInDescription import IncludeInDescription
from elenchos.nagios.NagiosPlugin import NagiosPlugin
from elenchos.nagios.NagiosStatus import NagiosStatus
from elenchos.nagios.PerformanceData import PerformanceData


class CheckNftablesPlugin(NagiosPlugin):
    """
    Élenchos plugin for the ruleset of nftables.
    """

    # ------------------------------------------------------------------------------------------------------------------
    def __init__(self, nft_path: str, warning: int, critical: int):
        """
        Object constructor.
        """
        NagiosPlugin.__init__(self, 'nftables')

        self.__nft_path: str = nft_path
        """
        The path to the nft executable.
        """

        self.__warning: int = warning
        """
        The warning level for the number of lines in the ruleset.
        """

        self.__critical: int = critical
        """
        The critical level for the number of lines in the ruleset.
        """

    # ------------------------------------------------------------------------------------------------------------------
    def __get_stats(self) -> Tuple[int, int]:
        """
        Counts the number of lines and the number of tables in the ruleset.
        """
        ruleset = subprocess.check_output(f'/usr/bin/sudo {self.__nft_path} list ruleset', shell=True, text=True)
        lines = ruleset.split('\n')
        n_lines = len(lines)
        n_tables = 0
        for line in lines:
            if line.startswith('table '):
                n_tables += 1

        return n_lines, n_tables

    # ------------------------------------------------------------------------------------------------------------------
    def _self_check(self) -> NagiosStatus:
        """
        Checks the CPU usage.
        """
        n_lines, n_tables = self.__get_stats()

        self.message = f'Found {n_tables} tables in {n_lines} lines'

        self._add_performance_data(PerformanceData(name='lines',
                                                   value=n_lines,
                                                   include_in_description=IncludeInDescription.NEVER,
                                                   warning=self.__warning,
                                                   critical=self.__critical,
                                                   type_check='desc'))

        self._add_performance_data(PerformanceData(name='tables',
                                                   value=n_lines,
                                                   include_in_description=IncludeInDescription.NEVER))

        return NagiosStatus.OK

# ----------------------------------------------------------------------------------------------------------------------
