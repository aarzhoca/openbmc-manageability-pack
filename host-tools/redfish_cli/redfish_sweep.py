#!/usr/bin/env python3
import argparse, json, requests
from urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bmc', required=True)
    ap.add_argument('--user', required=True)
    ap.add_argument('--password', required=True)
    args = ap.parse_args()
    print('TODO: Redfish sweep against', args.bmc)

if __name__ == '__main__':
    main()
