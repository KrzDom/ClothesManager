#import "@preview/tiaoma:0.3.0"

#let barcodes = json(bytes(sys.inputs.barcodes))

= Commands

== print
#tiaoma.code128("print")

= Items

#for code in barcodes [
== #code.name
#tiaoma.code128(code.id)
]
