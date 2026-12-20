"""Read-only ADS trace while operating Jog in the real HMI.

Usage: python Watch-Jog.py --seconds 45 --output jog-live.jsonl
No command, permission, safety, or recovery variables are written.
"""
import argparse
import json
import time
from pathlib import Path

import pyads


def snapshot(plc):
    robot = 'MAIN.UR_ALPHA.'
    jog = robot + 'JOG.'
    fields = {
        'state': (robot+'HMI_COMPONENT_S.stStatus.eState', pyads.PLCTYPE_INT),
        'tcp': (robot+'HMI_MANIPULATOR_S.bTCPSynchronized', pyads.PLCTYPE_BOOL),
        'operational': (jog+'HMI_JOG_S.bOperational', pyads.PLCTYPE_BOOL),
        'joint1': (jog+'HMI_JOG_S.stActualJoints.joint1', pyads.PLCTYPE_LREAL),
        'stopped': (robot+'stMotionStatus.bMotionStopped', pyads.PLCTYPE_BOOL),
        'pending': (jog+'bPending', pyads.PLCTYPE_BOOL),
        'owned': (jog+'bMotionOwned', pyads.PLCTYPE_BOOL),
        'stop_id': (robot+'_stopRequestId', pyads.PLCTYPE_UDINT),
        'stop_sequence': (robot+'_stopSequence', pyads.PLCTYPE_UDINT),
        'stop_confirmed': (robot+'_stopConfirmed', pyads.PLCTYPE_BOOL),
        'stop_rejected': (robot+'_stopRejected', pyads.PLCTYPE_BOOL),
        'command': (jog+'_commandId', pyads.PLCTYPE_UINT),
        'jog_state': (jog+'_state', pyads.PLCTYPE_INT),
        'reject': (jog+'sLastReject', pyads.PLCTYPE_STRING),
        'lifecycle_error': ('GVL_RUNTIME.HMI_RUNTIME_S.sLifecycleError', pyads.PLCTYPE_STRING),
    }
    return {key: plc.read_by_name(name, datatype) for key, (name, datatype) in fields.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seconds', type=float, default=45)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    with pyads.Connection('192.168.250.30.1.1', 851, '192.168.250.30') as plc:
        assert plc.read_by_name('GVL_SETTINGS.SET_UR_ALPHA.COMM.sRobotIP', pyads.PLCTYPE_STRING) == '192.168.250.200'
        start = time.monotonic()
        previous = None
        with args.output.open('w', encoding='utf-8') as log:
            while time.monotonic() - start < args.seconds:
                values = snapshot(plc)
                if values != previous:
                    line = json.dumps({'elapsed': round(time.monotonic()-start, 3), **values})
                    print(line, flush=True)
                    log.write(line+'\n')
                    log.flush()
                    previous = values
                time.sleep(0.05)


if __name__ == '__main__':
    main()
