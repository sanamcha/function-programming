"""
The functions for the course project.


Author: Sanam Maharjan
Date: May 27, 2025
"""

import introcs

def matching_parens(s):
	"""
	Returns True if the string s has a matching pair of parentheses.

	A matching pair of parentheses is an open parens '(' followed by a closing
	parens ')'.  Any thing can be between the two pair (including other parens).

	Example: matching_parens('A (B) C') returns True
	Example: matching_parens('A )B( C') returns False

	Parameter s: The string to check
	Precondition: s is a string (possibly empty)
	"""
	# Assert that s is a string
	assert type(s) == str, "Input must me string"

	# Search for the first open parens '('
	open_parens = introcs.find_str(s, '(')

	# Search for the first close parens ')' AFTER the open parens
	close_parens = introcs.find_str(s,')', open_parens + 1)

	# Compare both searches to -1 and return True if BOTH are not -1
	return open_parens !=-1 and close_parens != -1



def first_in_parens(s):
	"""
	Returns: The substring of s that is inside the first pair of parentheses.

	The first pair of parenthesis consist of the first instance of character
	'(' and the first instance of ')' that follows it.

	Example: first_in_parens('A (B) C') returns 'B'
	Example: first_in_parens('A (B) (C)') returns 'B'
	Example: first_in_parens('A ((B) (C))') returns '(B'

	Parameter s: a string to check
	Precondition: s is a string with a matching pair of parens '()'.
	"""
	# Assert that s is a string with a matching pair of parens
	assert type(s) == str, "Input must be string"
	assert matching_parens(s), "Input must contain a matching pair of parentheses."


	# Search for the first open parens '('
	open_parens = introcs.find_str(s, '(')

	# Search for the first close parens ')' AFTER the open parens
	close_parens = introcs.find_str(s, ')', open_parens + 1)

	# return substring of s that is inside the first pair of parentheses
	return s[open_parens + 1 : close_parens]





