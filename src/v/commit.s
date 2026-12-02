; Veranda Write on Veranda: the save's last step (files.c, overlay 2):
; Veranda's vr_commit (vrsave.h, its DECISIONS V640) gives the temporary
; file tmpname the document's name, the old file renamed aside first and
; deleted only after. Its code and this are in overlay 13 (overlay 2 and
; main RAM have no room for them), called through callb: the names are
; files.c's tmpname and docname, the result goes to t_arg.
;
; tmpname is the next file a save writes, never the one the pager reads
; the text back from: when the rename does not happen the pager reads
; tmpname, and files.c then changes its last letter (~CWRITE.TMP,
; ~CWRITE.TM2). w_srct: 1 while the pager reads the other spelling; that
; file (an earlier save's that did not finish) is deleted here, as the
; text is now in the new file (or in tmpname).
;
; Copyright (c) 2026 Marcin Spoczynski. MIT licence (see LICENSE).

.import _vr_commit, _FDelete, pushax, _tmpname, _docname, _t_arg, _w_srct
.export _w_commit

.segment "OVERLAY13"

_w_commit:
	lda #<_tmpname
	ldx #>_tmpname
	jsr pushax
	lda #<_docname
	ldx #>_docname
	jsr _vr_commit
	sta _t_arg
	lda _w_srct
	beq @1
	jsr flip
	lda #<_tmpname
	ldx #>_tmpname
	jsr _FDelete
	jsr flip
@1:	lda _t_arg
	sta _w_srct
	rts

flip:	lda _tmpname+10         ; ~CWRITE.TMP <-> ~CWRITE.TM2
	eor #'P' ^ '2'
	sta _tmpname+10
	rts
