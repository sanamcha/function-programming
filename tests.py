"""
The test script for the course project.

Author: Sanam Maharjan
Date: May 27, 2025
"""

import introcs
import funcs

def test_matching_parens():
	"""
	Test procedure for matching_parens
	"""

	print("Testing matching_parens")

	result = funcs.matching_parens('A (B) C')
	introcs.assert_equals(True, result)


	result = funcs.matching_parens('A )B( C')
	introcs.assert_false(result)

	result = funcs.matching_parens('(A)(B)(C)')
	introcs.assert_true(result)

	result = funcs.matching_parens('A ((B)) C')
	introcs.assert_true(result)

	result = funcs.matching_parens('A B C')
	introcs.assert_false(result)

	result = funcs.matching_parens('A (B@#) C')
	introcs.assert_equals(True, result)

	result = funcs.matching_parens('Only opening (')
	introcs.assert_false(result)

	result = funcs.matching_parens('Only closing )')
	introcs.assert_false(result)



def test_first_in_parens():
	""" 
	Test procedure for first_in_parens
	"""

	print("Testing first_in_parens")

	result = funcs.first_in_parens('A (B) C')
	introcs.assert_equals('B', result)

	result = funcs.first_in_parens('A (B) (C)')
	introcs.assert_equals('B', result)

	result = funcs.first_in_parens('A ((B) (C))')
	introcs.assert_equals('(B', result)

	result = funcs.first_in_parens("(X)(W)Y")
	introcs.assert_equals('X', result)
	
	result = funcs.first_in_parens("((A)(B)(C))")
	introcs.assert_equals('(A', result)

	result = funcs.first_in_parens("Only opening (()")
	introcs.assert_equals('(', result)

	result = funcs.first_in_parens("End of the string (finish)")
	introcs.assert_equals('finish', result)

	result = funcs.first_in_parens("(_)")
	introcs.assert_equals('_', result)

	result = funcs.first_in_parens("A(BC)(D)")
	introcs.assert_equals('BC', result)


	 


# Script Code
test_matching_parens()
test_first_in_parens()
print("Module funcs is working correctly")
