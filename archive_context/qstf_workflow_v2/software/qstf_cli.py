"""Explicit, import-safe command-line entry point. Never evaluates TOA residuals."""
import argparse,json,sys,unittest
from pathlib import Path
from qstf_pipeline import analyze,inspect_wideband

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    a=sub.add_parser('analyze');a.add_argument('--input-dir',required=True);a.add_argument('--config',required=True)
    a.add_argument('--output',required=True);a.add_argument('--require-frozen',action='store_true')
    b=sub.add_parser('inspect-wideband');b.add_argument('--input-dir',required=True);b.add_argument('--par-dir',required=True)
    b.add_argument('--output',required=True);b.add_argument('--require-frozen',action='store_true')
    sub.add_parser('self-test')
    args=p.parse_args(argv)
    try:
        if args.command=='analyze':result=analyze(args.input_dir,args.output,args.config,frozen=args.require_frozen)
        elif args.command=='inspect-wideband':result=inspect_wideband(args.input_dir,args.par_dir,args.output,frozen=args.require_frozen)
        else:
            suite=unittest.defaultTestLoader.discover(str(Path(__file__).parent),pattern='test_qstf.py')
            run=unittest.TextTestRunner(verbosity=2).run(suite)
            result={'tests':run.testsRun,'success':run.wasSuccessful()}
            print(json.dumps(result,sort_keys=True));return 0 if run.wasSuccessful() else 1
        print(json.dumps(result,sort_keys=True,allow_nan=False));return 0
    except (OSError,ValueError) as exc:
        print(str(exc),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
