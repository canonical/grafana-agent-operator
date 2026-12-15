# Copyright 2026 Canonical Ltd.
# See LICENSE file for licensing details.

from unittest.mock import patch

import pytest

from snap_management import get_system_arch


@pytest.mark.parametrize(
    "machine, expected",
    [
        ("x86_64", "amd64"),
        ("amd64", "amd64"),
        ("aarch64", "arm64"),
        ("arm64", "arm64"),
        ("ppc64le", "ppc64el"),
        ("s390x", "s390x"),
    ],
)
def test_system_arch_mapping(machine, expected):
    with patch("platform.machine", return_value=machine):
        assert get_system_arch() == expected


def test_system_arch_does_not_depend_on_platform_processor():
    # GIVEN `uname -p` yields nothing (e.g. uutils coreutils on ubuntu-26.04), so processor() is ""
    with patch("platform.processor", return_value=""), patch(
        "platform.machine", return_value="x86_64"
    ):
        # THEN the arch is still detected
        assert get_system_arch() == "amd64"
