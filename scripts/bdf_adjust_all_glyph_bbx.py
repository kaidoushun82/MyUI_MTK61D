import re

if __name__ == "__main__":
    import sys
    import os
    in_file = sys.argv[1]
    out_file = sys.argv[2]
    offx = int(sys.argv[3])
    offy = int(sys.argv[4])
    f1 = open(in_file, 'r')
    f2 = open(out_file, 'w')

    while True:
        r = f1.readline()
        if not r:
            break
        rs = str(r)
        if "BBX " in rs:
            rsm = re.match(r"BBX (.*) (.*) (.*) (.*)", rs)
            x = int(rsm[3])+offx
            y = int(rsm[4])+offy
            f2.write(f"BBX {rsm[1]} {rsm[2]} {x} {y}\n")
        else:
            f2.write(rs)
