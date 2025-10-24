# OpenBMC Manageability Pack

A clean-room, educational toolkit that demonstrates **manageability workflows for OpenBMC** platforms:
**sensors/FRU/SEL**, **Redfish/IPMI/PLDM/MCTP**, and **recovery/rollback + remote debug**.

## Quick start
- Create a virtualenv: `python3 -m venv .venv && source .venv/bin/activate`
- Install deps: `pip install -r host-tools/requirements.txt`
- Launch OpenBMC in QEMU (per upstream docs), then run:
```
python host-tools/redfish_cli/redfish_sweep.py --bmc https://127.0.0.1:8443 --user root --password 0penBmc
```
