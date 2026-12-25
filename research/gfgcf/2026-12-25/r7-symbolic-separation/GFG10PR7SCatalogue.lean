import Std

namespace GFGCF.SymbolicSeparation.Catalogue

set_option maxRecDepth 10000
set_option maxHeartbeats 0

-- Classical Collatz (ordinary): common length 2
theorem rate_0 : (3 : Nat)^6 < (2 : Nat)^5 * (2 : Nat)^6 := by decide

-- Ternary seven-cycle: common length 1
theorem rate_1 : (4 : Nat)^6 < (3 : Nat)^5 * (3 : Nat)^6 := by decide

-- Sierpiński triangle: common length 1
theorem rate_2 : (4 : Nat)^6 < (3 : Nat)^5 * (3 : Nat)^6 := by decide

-- Koch curve: common length 1
theorem rate_3 : (7 : Nat)^6 < (4 : Nat)^5 * (4 : Nat)^6 := by decide

-- Cantor dust: common length 1
theorem rate_4 : (5 : Nat)^6 < (4 : Nat)^5 * (4 : Nat)^6 := by decide

-- Vicsek fractal: common length 1
theorem rate_5 : (9 : Nat)^6 < (5 : Nat)^5 * (5 : Nat)^6 := by decide

-- Hexaflake: common length 1
theorem rate_6 : (11 : Nat)^6 < (7 : Nat)^5 * (7 : Nat)^6 := by decide

-- Sierpiński carpet: common length 1
theorem rate_7 : (11 : Nat)^6 < (8 : Nat)^5 * (8 : Nat)^6 := by decide

-- Three-of-four Cantor product: common length 1
theorem rate_8 : (17 : Nat)^6 < (9 : Nat)^5 * (9 : Nat)^6 := by decide

-- Pentaflake: common length 2
theorem rate_9 : (49 : Nat)^6 < (3 : Nat)^5 * (36 : Nat)^6 := by decide

-- Gosper curve: common length 1
theorem rate_10 : (13 : Nat)^6 < (7 : Nat)^5 * (7 : Nat)^6 := by decide

-- Menger sponge: common length 2
theorem rate_11 : (1521 : Nat)^6 < (5 : Nat)^5 * (400 : Nat)^6 := by decide

-- Terdragon: common length 2
theorem rate_12 : (16 : Nat)^6 < (3 : Nat)^5 * (9 : Nat)^6 := by decide

-- Hilbert curve: common length 2
theorem rate_13 : (25 : Nat)^6 < (4 : Nat)^5 * (16 : Nat)^6 := by decide

-- Sierpiński pentagon: common length 1
theorem rate_14 : (9 : Nat)^6 < (5 : Nat)^5 * (5 : Nat)^6 := by decide

-- Sierpiński hexagon: common length 3
theorem rate_15 : (1331 : Nat)^6 < (9 : Nat)^5 * (216 : Nat)^6 := by decide

-- Minkowski sausage: common length 2
theorem rate_16 : (225 : Nat)^6 < (8 : Nat)^5 * (64 : Nat)^6 := by decide

-- Two-by-five Cantor product: common length 3
theorem rate_17 : (2197 : Nat)^6 < (25 : Nat)^5 * (1000 : Nat)^6 := by decide

-- Three-by-four Cantor product: common length 2
theorem rate_18 : (289 : Nat)^6 < (3 : Nat)^5 * (144 : Nat)^6 := by decide

-- Four-by-five Cantor product: common length 2
theorem rate_19 : (529 : Nat)^6 < (5 : Nat)^5 * (400 : Nat)^6 := by decide

-- Eleven-of-thirteen Cantor set: common length 2
theorem rate_20 : (144 : Nat)^6 < (11 : Nat)^5 * (121 : Nat)^6 := by decide

-- Thirteen-of-fifteen Cantor set: common length 1
theorem rate_21 : (16 : Nat)^6 < (13 : Nat)^5 * (13 : Nat)^6 := by decide

-- Three-by-five Cantor product: common length 2
theorem rate_22 : (841 : Nat)^6 < (5 : Nat)^5 * (225 : Nat)^6 := by decide

-- Four-by-four Cantor product: common length 64
theorem rate_23 : (1414430149788231852676288931564393259755477871188002418354492595462286094183104888189441 : Nat)^6 < (170141183460469231731687303715884105728 : Nat)^5 * (115792089237316195423570985008687907853269984665640564039457584007913129639936 : Nat)^6 := by decide

-- Quadratic Koch: common length 1
theorem rate_24 : (7 : Nat)^6 < (5 : Nat)^5 * (5 : Nat)^6 := by decide

-- Revised Peano: common length 1
theorem rate_25 : (11 : Nat)^6 < (9 : Nat)^5 * (9 : Nat)^6 := by decide

-- Revised Sierpiński arrowhead: common length 1
theorem rate_26 : (4 : Nat)^6 < (3 : Nat)^5 * (3 : Nat)^6 := by decide

-- 17-of-35 Cantor: common length 1
theorem rate_27 : (21 : Nat)^6 < (17 : Nat)^5 * (17 : Nat)^6 := by decide

-- 19-of-39 Cantor: common length 1
theorem rate_28 : (22 : Nat)^6 < (19 : Nat)^5 * (19 : Nat)^6 := by decide

-- 23-of-47 Cantor: common length 1
theorem rate_29 : (26 : Nat)^6 < (23 : Nat)^5 * (23 : Nat)^6 := by decide

-- Hilbert octant: common length 2
theorem rate_30 : (81 : Nat)^6 < (8 : Nat)^5 * (64 : Nat)^6 := by decide

-- Vicsek corners and center: common length 1
theorem rate_31 : (10 : Nat)^6 < (9 : Nat)^5 * (9 : Nat)^6 := by decide

-- Ternary Cantor endpoints: common length 1
theorem rate_32 : (4 : Nat)^6 < (3 : Nat)^5 * (3 : Nat)^6 := by decide

-- Binary Sierpinski triangle: common length 1
theorem rate_33 : (5 : Nat)^6 < (4 : Nat)^5 * (4 : Nat)^6 := by decide

-- Deleted cells d=2: common length 1
theorem rate_34 : (10 : Nat)^6 < (9 : Nat)^5 * (9 : Nat)^6 := by decide

-- Deleted cells d=3: common length 1
theorem rate_35 : (28 : Nat)^6 < (27 : Nat)^5 * (27 : Nat)^6 := by decide

-- Deleted cells d=4: common length 1
theorem rate_36 : (82 : Nat)^6 < (81 : Nat)^5 * (81 : Nat)^6 := by decide

-- Deleted cells d=5: common length 1
theorem rate_37 : (244 : Nat)^6 < (243 : Nat)^5 * (243 : Nat)^6 := by decide

-- Deleted cells d=6: common length 1
theorem rate_38 : (730 : Nat)^6 < (729 : Nat)^5 * (729 : Nat)^6 := by decide

-- Deleted cells d=7: common length 1
theorem rate_39 : (2188 : Nat)^6 < (2187 : Nat)^5 * (2187 : Nat)^6 := by decide

-- Deleted cells d=8: common length 1
theorem rate_40 : (6562 : Nat)^6 < (6561 : Nat)^5 * (6561 : Nat)^6 := by decide

-- Deleted cells d=9: common length 1
theorem rate_41 : (19684 : Nat)^6 < (19683 : Nat)^5 * (19683 : Nat)^6 := by decide

-- Deleted cells d=10: common length 1
theorem rate_42 : (59050 : Nat)^6 < (59049 : Nat)^5 * (59049 : Nat)^6 := by decide

-- Thue-Morse d=2: common length 1
theorem rate_43 : (5 : Nat)^6 < (4 : Nat)^5 * (4 : Nat)^6 := by decide

-- Thue-Morse d=3: common length 1
theorem rate_44 : (9 : Nat)^6 < (8 : Nat)^5 * (8 : Nat)^6 := by decide

-- Thue-Morse d=4: common length 1
theorem rate_45 : (17 : Nat)^6 < (16 : Nat)^5 * (16 : Nat)^6 := by decide

-- Thue-Morse d=5: common length 1
theorem rate_46 : (33 : Nat)^6 < (32 : Nat)^5 * (32 : Nat)^6 := by decide

-- Thue-Morse d=6: common length 1
theorem rate_47 : (65 : Nat)^6 < (64 : Nat)^5 * (64 : Nat)^6 := by decide

-- Thue-Morse d=7: common length 1
theorem rate_48 : (129 : Nat)^6 < (128 : Nat)^5 * (128 : Nat)^6 := by decide

-- Thue-Morse d=8: common length 1
theorem rate_49 : (257 : Nat)^6 < (256 : Nat)^5 * (256 : Nat)^6 := by decide

-- Thue-Morse d=9: common length 1
theorem rate_50 : (513 : Nat)^6 < (512 : Nat)^5 * (512 : Nat)^6 := by decide

-- Thue-Morse d=10: common length 1
theorem rate_51 : (1025 : Nat)^6 < (1024 : Nat)^5 * (1024 : Nat)^6 := by decide

-- Bedford-McMullen carpet: common length 1
theorem rate_52 : (7 : Nat)^6 < (6 : Nat)^5 * (6 : Nat)^6 := by decide

-- Pascal cells modulo 3: common length 1
theorem rate_53 : (19 : Nat)^6 < (9 : Nat)^5 * (9 : Nat)^6 := by decide

-- Fibonacci-word curve: common length 1
theorem rate_54 : (14 : Nat)^6 < (13 : Nat)^5 * (13 : Nat)^6 := by decide

-- Paperfolding dragon: common length 1
theorem rate_55 : (17 : Nat)^6 < (16 : Nat)^5 * (16 : Nat)^6 := by decide

-- Vicsek cross adjacency: common length 1
theorem rate_56 : (9 : Nat)^6 < (5 : Nat)^5 * (5 : Nat)^6 := by decide

-- Rauzy substitution: common length 1
theorem rate_57 : (15 : Nat)^6 < (7 : Nat)^5 * (7 : Nat)^6 := by decide

-- Sierpinski tetrahedron omitted-corner weights: common length 1
theorem rate_58 : (17 : Nat)^6 < (8 : Nat)^5 * (8 : Nat)^6 := by decide

-- Koch turns at two scales: common length 1
theorem rate_59 : (33 : Nat)^6 < (16 : Nat)^5 * (16 : Nat)^6 := by decide

-- Classical Collatz (shortcut): common length 1
theorem rate_60 : (3 : Nat)^6 < (2 : Nat)^5 * (2 : Nat)^6 := by decide

#print axioms rate_0
#print axioms rate_1
#print axioms rate_2
#print axioms rate_3
#print axioms rate_4
#print axioms rate_5
#print axioms rate_6
#print axioms rate_7
#print axioms rate_8
#print axioms rate_9
#print axioms rate_10
#print axioms rate_11
#print axioms rate_12
#print axioms rate_13
#print axioms rate_14
#print axioms rate_15
#print axioms rate_16
#print axioms rate_17
#print axioms rate_18
#print axioms rate_19
#print axioms rate_20
#print axioms rate_21
#print axioms rate_22
#print axioms rate_23
#print axioms rate_24
#print axioms rate_25
#print axioms rate_26
#print axioms rate_27
#print axioms rate_28
#print axioms rate_29
#print axioms rate_30
#print axioms rate_31
#print axioms rate_32
#print axioms rate_33
#print axioms rate_34
#print axioms rate_35
#print axioms rate_36
#print axioms rate_37
#print axioms rate_38
#print axioms rate_39
#print axioms rate_40
#print axioms rate_41
#print axioms rate_42
#print axioms rate_43
#print axioms rate_44
#print axioms rate_45
#print axioms rate_46
#print axioms rate_47
#print axioms rate_48
#print axioms rate_49
#print axioms rate_50
#print axioms rate_51
#print axioms rate_52
#print axioms rate_53
#print axioms rate_54
#print axioms rate_55
#print axioms rate_56
#print axioms rate_57
#print axioms rate_58
#print axioms rate_59
#print axioms rate_60

end GFGCF.SymbolicSeparation.Catalogue
