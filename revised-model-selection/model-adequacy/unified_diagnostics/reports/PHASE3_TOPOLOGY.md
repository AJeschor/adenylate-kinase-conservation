# Phase 3 topology (read-only)

Canonical base `.treefile` vs Batch2 `-bnni` `.treefile`. Unrooted; `n=352` internal; `n=355` leaves. RF = base-only + support-only; normalized `RF/(2*(n-3))`. No originals changed; no inference; no scf reuse; no +ASC; `K>=n`; no conservation.

|model|n|base splits|support splits|shared|base-only|support-only|RF|norm RF|len base→support|nz base→support|
|---|---|---|---|---|---|---|---|---|---|---|
|Q.YEAST+I+G4|355|352|352|264|88|88|176|0.25000|170.3746→169.5966|3→4|
|LG+I+R7|355|352|352|291|61|61|122|0.17330|172.2005→167.4836|2→2|
|Q.YEAST+I+R8|355|352|352|273|79|79|158|0.22443|184.2382→182.7886|2→1|
|LG+I+R8|355|352|352|258|94|94|188|0.26705|172.8888→172.1779|1→2|

Support `UFBoot≥95`+`SH-aLRT≥80` screening only; not proof; not `scf/gcf`; `scf` not assumed `k`; `gcf` not run; no independent gene trees; `MFP RF=134` separate; `n=352`.