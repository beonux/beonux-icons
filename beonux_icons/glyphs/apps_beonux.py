"""beonux's own system apps: first run, extensions, firmware, containers, recovery, installation."""

from .base import arc, drawn, poly, rect

# First run: the sun rising over a new horizon.
WELCOME = drawn(
    fill="M5 16.5A7 7 0 0 1 19 16.5Z",
    line=("M3 16.5H21", "M12 4V6.5M5.6 6.6L7.3 8.3M18.4 6.6L16.7 8.3", "M8 19.5H16"),
    small=drawn(fill="M5 15.5A7 7 0 0 1 19 15.5Z", line=("M3 15.5H21", "M12 4V6")),
)
# System extensions (sysext): a module snapped onto the system block.
SYSEXT = drawn(
    fill=(
        "M3.5 10.5C3.5 9.4 4.4 8.5 5.5 8.5H10.5V13.5H15.5V18.5C15.5 19.6 14.6 20.5 13.5 20.5H5.5C4.4 20.5 3.5 19.6 3.5 18.5Z",
        rect(12.5, 3.5, 8, 8, 1.8),
    ),
    line="M16.5 5.6V9.4M14.6 7.5H18.4",
)
# Firmware: the chip with a renewing arrow.
FIRMWARE = drawn(
    fill=rect(5.5, 5.5, 13, 13, 2.4),
    line=(
        "M9 3.5V5.5M12 3.5V5.5M15 3.5V5.5M9 18.5V20.5M12 18.5V20.5M15 18.5V20.5",
        arc(12, 12, 3.2, 210, 480),
        poly(8.2, 9.4, 9.2, 10.4, 10.4, 9.4),
    ),
    small=drawn(fill=rect(5, 5, 14, 14, 2.6), line=arc(12, 12, 3.4, 210, 480)),
)
# Containers (Distrobox): a ribbed shipping container.
CONTAINERS = drawn(
    fill=rect(3.5, 6, 17, 12, 1.8),
    line="M7.5 9V15M10.5 9V15M13.5 9V15M16.5 9V15",
    small=drawn(fill=rect(3.5, 6, 17, 12, 1.8), line="M9 9.5V14.5M15 9.5V14.5"),
)
# Recovery and Reset: the first-aid case.
RECOVERY = drawn(
    fill=rect(3.5, 7.5, 17, 12, 2.5),
    line=("M9 7.5V6C9 5.2 9.7 4.5 10.5 4.5H13.5C14.3 4.5 15 5.2 15 6V7.5", "M12 10.5V16.5M9 13.5H15"),
)
# Install: the system comes down onto a disk.
INSTALL = drawn(
    fill=rect(3.5, 13, 17, 7, 2.2),
    line=("M12 3.5V9.8M9 6.9L12 9.9L15 6.9", "M7 16.5H12M16.9 16.5H17"),
    small=drawn(fill=rect(3.5, 13, 17, 7, 2.2), line="M12 3V9.5M8.8 6.6L12 9.8L15.2 6.6"),
)
