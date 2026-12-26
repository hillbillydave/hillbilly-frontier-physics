; Restricted formal checks for DOI 10.5281/zenodo.19864167.
; Run: z3 co-scientist-outputs/informational-geometry-audit/formal_checks.smt2
; Tested with Z3 5.4.1. Expected: unsat sat unsat unsat unsat unsat unsat sat.
; These are real-arithmetic SMT obligations, not a Lean proof of the physical theory.
; unsat means no counterexample satisfies the explicit hypotheses.
; sat is deliberately expected for two invalid implications.
; A timeout/unknown is not a successful verification.
(set-option :timeout 30000)
(set-logic QF_NRA)

; F01: Planck identity using Fn=h/(c*tau^2).
; P is an arbitrary positive real standing for 2*pi. No transcendental facts needed.
; All denominator clearing is justified by strict positivity.
(declare-const h Real)
(declare-const c Real)
(declare-const G Real)
(declare-const tau Real)
(declare-const P Real)
(declare-const hbar Real)
(declare-const Fn Real)
(declare-const FP Real)
(declare-const TP2 Real)
(assert (and (> h 0) (> c 0) (> G 0) (> tau 0) (> P 0)
             (> hbar 0) (> FP 0) (> TP2 0)))
(assert (= (* hbar P) h))
(assert (= (* Fn c tau tau) h))
(assert (= (* FP G) (* c c c c)))
(assert (= (* TP2 c c c c c) (* hbar G)))
(assert (distinct (* Fn tau tau) (* P FP TP2)))
(echo "F01 expected unsat: corrected force gives Planck identity")
(check-sat)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F02: Adding nonnegative energy does not guarantee a nonnegative total.
(declare-const negative Real)
(declare-const positive Real)
(assert (< negative 0))
(assert (>= positive 0))
(assert (< (+ negative positive) 0))
(echo "F02 expected sat: positivity-addition counterexample")
(check-sat)
(get-model)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F03: A causal tangent of a one-time product with positive internal metric
; projects to a causal base tangent. ct2=c^2 dt^2, X=|dx|^2, Y=gamma(v,v).
(declare-const ct2 Real)
(declare-const X Real)
(declare-const Y Real)
(assert (>= Y 0))
(assert (<= (+ (- ct2) X Y) 0))
(assert (> (+ (- ct2) X) 0))
(echo "F03 expected unsat: no locally spacelike causal projection")
(check-sat)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F04: Softening Duffing: E=p^2/2+a*q^2/2-g*q^4/4, a,g>0.
; E < a^2/(4g) cannot coexist with q^2=a/g.
; Energy conservation and continuity are analytic prerequisites, not proved here.
(declare-const a Real)
(declare-const g Real)
(declare-const q Real)
(declare-const p Real)
(declare-const E Real)
(assert (and (> a 0) (> g 0)))
(assert (= (* 4 g E)
           (- (+ (* 2 g p p) (* 2 g a q q)) (* g g q q q q))))
(assert (< (* 4 g E) (* a a)))
(assert (= (* g q q) a))
(echo "F04 expected unsat: sub-barrier orbit cannot touch softening barrier")
(check-sat)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F05: Hardening Duffing energy bounds the coordinate: a*q^2 <= 2E.
(declare-const a Real)
(declare-const b Real)
(declare-const q Real)
(declare-const p Real)
(declare-const E Real)
(assert (and (> a 0) (>= b 0)))
(assert (= (* 4 E) (+ (* 2 p p) (* 2 a q q) (* b q q q q))))
(assert (> (* a q q) (* 2 E)))
(echo "F05 expected unsat: hardening energy bounds displacement")
(check-sat)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F06: With signature (-,+,+,+), u=(1,0,0,0), orthogonality forces R^0=0.
; It is then impossible to have R^2=-L0^2 for nonzero real L0.
(declare-const rx Real)
(declare-const ry Real)
(declare-const rz Real)
(declare-const L0 Real)
(assert (> L0 0))
(assert (= (+ (* rx rx) (* ry ry) (* rz rz)) (- (* L0 L0))))
(echo "F06 expected unsat: orthogonal real radius has no negative squared norm")
(check-sat)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F07: If the true stress tensor is block diagonal, an internal-zero-velocity
; lift of a negative-energy timelike base observer still has negative energy.
; The metric argument showing the lift is timelike is stated in the notebook.
(declare-const Tuu Real)
(declare-const Ivv Real)
(assert (< Tuu 0))
(assert (= Ivv 0))
(assert (>= (+ Tuu Ivv) 0))
(echo "F07 expected unsat: block WEC cannot be restored for all lifted observers")
(check-sat)

(reset)
(set-option :timeout 30000)
(set-logic QF_NRA)
; F08: Small initial displacement alone does not imply sub-barrier softening energy.
; a=g=1, q=0, p=1 gives E=1/2 > Ebarrier=1/4.
(declare-const a Real)
(declare-const g Real)
(declare-const q Real)
(declare-const p Real)
(declare-const E Real)
(assert (and (= a 1) (= g 1) (= q 0) (= p 1)))
(assert (= (* 4 g E)
           (- (+ (* 2 g p p) (* 2 g a q q)) (* g g q q q q))))
(assert (< (* g q q) a))
(assert (> (* 4 g E) (* a a)))
(echo "F08 expected sat: small displacement can have escaping energy")
(check-sat)
(get-model)
