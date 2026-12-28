"""Within this document the data objects used throughout the dialog manager are stored"""

from enum import Enum, unique
from collections.abc import Callable
from typing import NamedTuple

from src.dialog_manager.states.state import States

@unique
class MatchType(Enum):
	"""Used to indicate whether a keyword had a direct, 
	indirect or no match with the restaurant database"""
	DIRECT = 0
	INDIRECT = 1
	NO_MATCH = 2

type Feature = str
type FeatureValue = str

class Keyword(NamedTuple):
	"""Used to indicate a found feature and its value. 
	This way, we can index on names instead of numbers which provides more clarity"""
	feature: Feature
	value: FeatureValue

class Keyword2MatchType(NamedTuple):
	"""Maps a keyword to a matchtype"""
	keyword: Keyword
	matchtype: MatchType

class Transition(NamedTuple):
	"""Shows the transition from a state to another state and 
	the corresponding action corresponding to the transition"""
	current_state: States
	next_state: States
	action: Callable[[], str]