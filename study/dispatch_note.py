"""Enumerate dispatch menus and ticket allocations exactly. Python standard library."""
import argparse
import csv
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TEN=10
ENDPOINTS=(Q(1,10),Q(9,10))
def score(serve,correct):
    return Q(1,5)+Q(4,5)*serve*correct-Q(1+4*serve,40)

def main(check=False):
    cases=[]
    for first,second in product([False,True],repeat=2):
        separate=(min(score(first,p) for p in ENDPOINTS)+min(score(second,1-p) for p in ENDPOINTS))/2
        by_k=[]
        for count in range(1,TEN):
            ids=range(TEN)
            tickets=list(permutations(ids,2))
            outcomes=[(score(first,i<count)+score(second,j>=count))/2 for i,j in tickets]
            if first and second:
                # The second station draws without replacement from the same batch.
                jointly_correct = sum(i < count and j >= count for i, j in tickets)
                joint_probability = Q(jointly_correct, len(tickets))
                assert joint_probability == Q(count, TEN) * Q(TEN - count, TEN - 1)
                if count == TEN // 2:
                    print(f"Both deliveries correct with five A and five B tickets: {joint_probability}")
            mean=sum(outcomes)/len(outcomes)
            p=Q(count,TEN)
            assert mean==(score(first,p)+score(second,1-p))/2
            by_k.append(mean)
        common=min(by_k)
        slopes=(Q(4,5)*first,-Q(4,5)*second)
        assert common-separate==Q(2,5)*(sum(map(abs,slopes))/2-abs(sum(slopes)/2))
        cases.append([int(first),int(second),str(separate),str(common),f'{float(separate):.3f}',f'{float(common):.3f}'])
    assert [c[2:4] for c in cases]==[['7/40','7/40'],['33/200','33/200'],['33/200','33/200'],['31/200','19/40']]
    table = [['station_1_A','station_2_B','separate_exact','shared_exact','separate_decimal','shared_decimal'],
             *[[str(value) for value in case] for case in cases]]
    path = ROOT/'ticket_scores.csv'
    if check:
        with path.open(encoding='utf-8', newline='') as stream:
            if list(csv.reader(stream)) != table:
                raise ValueError('Archived scores differ from ticket enumeration')
    else:
        with path.open('w',encoding='utf-8',newline='') as stream:
            csv.writer(stream).writerows(table)
    print('Four route combinations, nine batch compositions, 90 ordered allocations per composition verified.')
if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check the released table without overwriting it')
    main(parser.parse_args().check)
