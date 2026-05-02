from cleo.helpers import option
from elenchos.command.CheckCommand import CheckCommand

from elenchos_check_nftables.CheckNftablesPlugin import CheckNftablesPlugin


class CheckNftablesCommand(CheckCommand):
    """
    A Élenchos command for checking the number of lines in the ruleset of nftables.
    """
    name = 'check:nftables'
    description = 'Test the number of lines in the ruleset of nftables.'
    options = [option('nft',
                      description='The path to the nft executable.',
                      flag=False,
                      value_required=True,
                      default='/usr/sbin/nft'),
               option('warning',
                      'w',
                      description='The warning level for the number of lines in the ruleset.',
                      flag=False,
                      value_required=True),
               option('critical',
                      'c',
                      description='The critical level for the number of lines in the ruleset.',
                      flag=False,
                      value_required=True)]

    # ------------------------------------------------------------------------------------------------------------------
    def _handle(self) -> int:
        """
        Executes this command.
        """
        plugin = CheckNftablesPlugin(self.option('nft'), int(self.option('warning')), int(self.option('critical')))

        return plugin.check().value

# ----------------------------------------------------------------------------------------------------------------------
