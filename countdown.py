import argparse, datetime, time, sys

def main():
    p = argparse.ArgumentParser(description="Countdown & date calculator")
    sub = p.add_subparsers(dest="cmd")
    t = sub.add_parser("timer")
    t.add_argument("seconds", type=int)
    d = sub.add_parser("to")
    d.add_argument("date", help="YYYY-MM-DD")
    f = sub.add_parser("from")
    f.add_argument("date", help="YYYY-MM-DD")
    args = p.parse_args()
    if args.cmd == "timer":
        for i in range(args.seconds, -1, -1):
            m, s = divmod(i, 60)
            h, m = divmod(m, 60)
            sys.stdout.write(f"\r{h:02d}:{m:02d}:{s:02d}")
            sys.stdout.flush()
            if i > 0: time.sleep(1)
        print(" Done!")
    elif args.cmd == "to":
        target = datetime.datetime.strptime(args.date, "%Y-%m-%d").date()
        delta = target - datetime.date.today()
        print(f"{delta.days} days until {args.date}")
    elif args.cmd == "from":
        start = datetime.datetime.strptime(args.date, "%Y-%m-%d").date()
        delta = datetime.date.today() - start
        print(f"{delta.days} days since {args.date}")
    else:
        p.print_help()

if __name__ == "__main__":
    main()
