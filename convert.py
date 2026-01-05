from converters.converter_standard import *
from converters.converter_twos import *
from converters.converter_excess import *
from converters.converter_floating import * # format: bin_to_dec_float("<binary>", "seeemmmm") -> first string is binary number and the second specifies how big exponent field and mantissa are
from converters.converter_ascii import *
# use here

bin_to_dec_float("01011010")

dec_to_bin_twos(-13, 8)
