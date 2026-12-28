# CSBAD-01: reductions

R01.1: If two states x,y have equal observations but different viability labels, no function classify:O→Bool agrees with live at all states. Proof: equality of observations implies equality of classifier outputs by congruence; exact classification then gives equal labels, contradiction. R01.2: If a decoder recovers each state from its observation, define classify(o)=live(decode(o)); the left-inverse identity proves correctness.
