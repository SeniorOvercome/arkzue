# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Add our Python library directory to the module search path.

Usage:

    import scripts_path # pylint: disable=unused-import
    from mbedtls_framework import ...
"""

# Copyright The Mbed TLS Contributors
# SPDX-License-Identifier: Apache-2.0 OR GPL-2.0-or-later
#

import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__),
                             os.path.pardir,
                             'scripts'))
