#!/bin/bash

# CVE-2026-107814: Warn if the mysql user's HOME directory is writable by
# the mysql user. An attacker with FILE privilege could plant a malicious
# .bashrc/.bash_profile there, which would execute if an admin ever runs
# 'su -s /bin/bash - mysql' or 'sudo -u mysql bash'.
#
# The home directory must be read from the user database, not from the
# '$HOME' environment variable. systemd does not set '$HOME' in the
# service environment when the user's home directory is '/' (it treats
# it as "no home directory"), so '$HOME' would expand to an empty string
# in the 'ExecStartPost=' context and this check would misfire on every
# start of a correctly configured system.

home="$(getent passwd mysql | cut -d: -f6)"

if [ -n "$home" ] && [ "$home" != "/" ] && [ "$home" != "/nonexistent" ] && [ "$home" != "/dev/null" ]
then
cat <<EOF >&2
Warning: Insecure MariaDB home directory detected: ${home}
Please change it to '/' to ensure that code cannot be run using
${home}/.bashrc or ${home}/.bash_profile if ever logging in as
the 'mysql' user.
To change the home directory: usermod -d / mysql
More information: https://www.cve.org/CVERecord?id=CVE-2026-107814
EOF
fi
