'''
Main script.

Example
-------
python scripts/main.py fit --config config/vit_fmnist.yaml

'''

import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from lightning.pytorch.cli import LightningCLI


def main():
    cli = LightningCLI()


if __name__ == '__main__':
    main()
