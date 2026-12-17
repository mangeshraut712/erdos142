"""Typeset the exact coefficient table directly from the checked input."""
from pathlib import Path
import json
def form(v):
    return ' & '.join(map(str,v))
def main():
    data=json.loads((Path(__file__).parent/'gates.json').read_bytes())
    rows=[(p,*row) for p,block in data for row in block]
    assert len(rows)==49
    a=rows[:24]+[('','','','')]
    b=rows[24:]
    print(r'''\begin{table}[htbp]
\centering
\setlength{\tabcolsep}{3pt}
\caption{Replacement forms for the two lifts. All entries, including $p$,
are in units of $10^{-6}$. Read the left block first.}
\label{cl:planes}
\begin{tabular}{rrrr@{\hskip 12pt}rrrr}
\toprule
$p$&$A$&$B$&$C$&$p$&$A$&$B$&$C$\\
\midrule''')
    for v,w in zip(a,b):
        print(form(v)+' & '+form(w)+r' \\')
    print(r'''\bottomrule
\end{tabular}
\end{table}''')
if __name__=='__main__':main()
