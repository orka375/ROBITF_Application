"""Prepare Alpha's HMI ADS interface on the local RoboDK simulation.

python tools/Prepare-PickAt.py [--start]
Does not supply safety inputs or fake object evidence. Start uses the HMI mailbox.
"""
import argparse
import json
import time

import pyads


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start', action='store_true')
    args = parser.parse_args()
    with pyads.Connection('192.168.250.30.1.1', 851, '192.168.250.30') as plc:
        def read(name, datatype):
            return plc.read_by_name(name, datatype)

        def write(name, value, datatype):
            plc.write_by_name(name, value, datatype)

        if read('GVL_SETTINGS.SET_UR_ALPHA.COMM.sRobotIP', pyads.PLCTYPE_STRING) != '192.168.250.200':
            raise RuntimeError('This preparation is restricted to the RoboDK simulator endpoint')
        if plc.read_state()[0] != pyads.ADSSTATE_RUN:
            raise RuntimeError('PLC must be running')
        for component in ('SET_PICK', 'SET_UR_ALPHA', 'SET_UR_ALPHA.COMM'):
            write('GVL_SETTINGS.' + component + '.bHmiControlEnabled', True, pyads.PLCTYPE_BOOL)

        # Initial startup has fresh feedback but no correlated standstill result.
        comm = 'MAIN.UR_ALPHA.UR_COMM.'
        if not read(comm + 'HMI_UNITCOMMUNICATION_S.stStopStatus.bStandstillVerified', pyads.PLCTYPE_BOOL):
            request = max(read('MAIN.nLifecycleRequest', pyads.PLCTYPE_UDINT),
                          read(comm + '_hmiLastRequestId', pyads.PLCTYPE_UDINT)) + 1
            write(comm + 'HMI_UNITCOMMUNICATION_C.nRequestId', request, pyads.PLCTYPE_UDINT)
            write(comm + 'HMI_UNITCOMMUNICATION_C.bStopMotion', True, pyads.PLCTYPE_BOOL)

        deadline = time.monotonic() + 8
        while not read('GVL_RUNTIME.HMI_RUNTIME_S.bPickPermitted', pyads.PLCTYPE_BOOL):
            if time.monotonic() >= deadline:
                raise RuntimeError('PickAt not permitted; inspect HMI runtime/component diagnostics')
            time.sleep(.1)
        root = 'MAIN.PICK.HMI_EXECUTABLE_V2_'
        if not read(root + 'S.bCanExecute', pyads.PLCTYPE_BOOL):
            raise RuntimeError('HMI Execute unavailable; check active execution and diagnostics')
        print('Alpha ready; PickAt HMI control and Execute enabled.', flush=True)
        if not args.start:
            return
        request = read(root + 'S.nRequestIdFloor', pyads.PLCTYPE_ULINT) + 1
        for field, value, datatype in (
            ('nRequestId', request, pyads.PLCTYPE_ULINT),
            ('nComponentId', 300, pyads.PLCTYPE_UDINT),
            ('nExecutionId', 0, pyads.PLCTYPE_ULINT),
            ('bExecute', True, pyads.PLCTYPE_BOOL),
        ):
            write(root + 'C.' + field, value, datatype)
        deadline = time.monotonic() + 90
        previous = None
        while time.monotonic() < deadline:
            time.sleep(.2)
            if read(root + 'S.stLastReceipt.nRequestId', pyads.PLCTYPE_ULINT) != request:
                continue
            accepted = read(root + 'S.stLastReceipt.bAccepted', pyads.PLCTYPE_BOOL)
            if not accepted:
                raise RuntimeError(read(root + 'S.stLastReceipt.stError.sMessage', pyads.PLCTYPE_STRING))
            state = read(root + 'S.stExecution.eState', pyads.PLCTYPE_INT)
            if state != previous:
                print(json.dumps({'request': request, 'state': state}), flush=True)
                previous = state
            if state >= 100:
                message = read(root + 'S.stLastResult.stError.sMessage', pyads.PLCTYPE_STRING)
                print(message or 'PickAt completed', flush=True)
                if state != 100:
                    raise SystemExit(1)
                return
        raise RuntimeError('Monitoring deadline reached; inspect the current execution in HMI')


if __name__ == '__main__':
    main()
