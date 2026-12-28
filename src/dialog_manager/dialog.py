"""Withint this document, the dialog manager's implementation is stored."""

from src.dialog_manager.states.state import States
from src.dialog_manager.states.welcome import Welcome
from src.dialog_manager.states.inform_welcome import InformWelcome
from src.dialog_manager.states.request_area import RequestArea
from src.dialog_manager.states.inform_area import InformArea
from src.dialog_manager.states.request_food import RequestFood
from src.dialog_manager.states.inform_food import InformFood
from src.dialog_manager.states.request_price import RequestPrice
from src.dialog_manager.states.inform_price import InformPrice
from src.dialog_manager.states.request_more import RequestMore
from src.dialog_manager.states.inform_restaurant import InformRestaurant
from src.dialog_manager.states.suggest import Suggest
from src.dialog_manager.states.inform_suggest import InformSuggest
from src.dialog_manager.states.describe import Describe
from src.dialog_manager.states.end import End
from src.dialog_manager.manager import Manager
from src.utils.data_objects import Transition, Keyword, Keyword2MatchType, MatchType, Feature, FeatureValue

from typing import Dict, Tuple, List
import pandas as pd

import Levenshtein
import random
import spacy
from copy import deepcopy

class DialogManager(Manager):
	"""The dialog manager class extends the manager class with the implementation of
	transitions to create an actual dialog"""

	def __init__(self, delay:bool, caps:bool, res:bool, base:bool) -> None:
		"""The constructor of the DialogManager extending the Manager (FSM) architecture
		with variables needed to create a dialog and turn features on or off
		
		Parameters
		----------
		delay: bool
			Whether the systems' response should delay in its response
		caps: bool
			Whether the systems' response should be in all capital letters
		res: bool
			Whether the system should allow the user to restart the dialog
		base: bool
			Whether the system should use the baseline with rules or improved model
		"""
		super(DialogManager, self).__init__()
		self._delay: bool = delay
		self._caps: bool = caps
		self._res: bool = res
		self._base = base
		if base:
			self._chosen_model = "models/baselines/baseline2.pkl"
		else:
			self._chosen_model = "models/improved_models/lr_bow_21_raw_data.pkl"
		self._restaurant_index: int = 0
		self._ix_suggested_restaurant: int = None
		self._create_graph()
		self._nlp = spacy.load("en_core_web_sm")
		self._keyword_history: List[List[Keyword2MatchType]] = []
		self._preferences: Dict[Keyword] = {"area": None, "food": None, "pricerange": None}
		self._additional_preference: str = None
		self._load_restaurants()
		self._restaurants: pd.DateFrame = pd.DataFrame(columns=self.df_restaurants.columns)

	def _create_graph(self) -> None:
		"""Within this function the states for the dialog manager are created as well
		as the transitions between the states"""
		# STATES
		self._add_state(Welcome(States.WELCOME))
		self._add_state(InformWelcome(States.INFORM_WELCOME))
		self._add_state(RequestArea(States.REQUEST_AREA))
		self._add_state(InformArea(States.INFORM_AREA))
		self._add_state(RequestFood(States.REQUEST_FOOD))
		self._add_state(InformFood(States.INFORM_FOOD))
		self._add_state(RequestPrice(States.REQUEST_PRICE))
		self._add_state(InformPrice(States.INFORM_PRICE))
		self._add_state(RequestMore(States.REQUEST_MORE))
		self._add_state(InformRestaurant(States.INFORM_RESTAURANT))
		self._add_state(Suggest(States.SUGGEST))
		self._add_state(InformSuggest(States.INFORM_SUGGEST))
		self._add_state(Describe(States.DESCRIBE))
		self._add_state(End(States.END))

		# TRANSITIONS
		## Welcome ->
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.INFORM_WELCOME, action=self._inform))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.REQUEST_AREA, action=self._request))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.INFORM_AREA, action=self._inform))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.REQUEST_FOOD, action=self._request))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.INFORM_FOOD, action=self._inform))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.WELCOME, next_state=States.END, action=self._end))
		## Inform Welcome ->
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.INFORM_WELCOME, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.REQUEST_AREA, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.INFORM_AREA, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.REQUEST_FOOD, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.INFORM_FOOD, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_WELCOME, next_state=States.END, action=self._end))
		## Request Area ->
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.REQUEST_AREA, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.INFORM_AREA, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.REQUEST_FOOD, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.INFORM_FOOD, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_AREA, next_state=States.END, action=self._end))
		## Inform Area ->
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.REQUEST_AREA, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.INFORM_AREA, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.REQUEST_FOOD, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.INFORM_FOOD, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_AREA, next_state=States.END, action=self._end))
		## Request Food ->
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.REQUEST_FOOD, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.INFORM_FOOD, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_FOOD, next_state=States.END, action=self._end))
		## Inform Food ->
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.REQUEST_FOOD, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.INFORM_FOOD, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_FOOD, next_state=States.END, action=self._end))
		## Request Pricerange ->
		self._add_transition(Transition(current_state=States.REQUEST_PRICE, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.REQUEST_PRICE, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_PRICE, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_PRICE, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_PRICE, next_state=States.END, action=self._end))
		## Inform Pricerange ->
		self._add_transition(Transition(current_state=States.INFORM_PRICE, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.INFORM_PRICE, next_state=States.REQUEST_PRICE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_PRICE, next_state=States.INFORM_PRICE, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_PRICE, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.INFORM_PRICE, next_state=States.END, action=self._end))
		## Request More ->
		self._add_transition(Transition(current_state=States.REQUEST_MORE, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.REQUEST_MORE, next_state=States.INFORM_WELCOME, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_MORE, next_state=States.REQUEST_MORE, action=self._request))
		self._add_transition(Transition(current_state=States.REQUEST_MORE, next_state=States.INFORM_RESTAURANT, action=self._inform))
		self._add_transition(Transition(current_state=States.REQUEST_MORE, next_state=States.SUGGEST, action=self._suggest))
		self._add_transition(Transition(current_state=States.REQUEST_MORE, next_state=States.END, action=self._end))
		# Inform Restaurant ->
		self._add_transition(Transition(current_state=States.INFORM_RESTAURANT, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.INFORM_RESTAURANT, next_state=States.INFORM_WELCOME, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_RESTAURANT, next_state=States.INFORM_RESTAURANT, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_RESTAURANT, next_state=States.SUGGEST, action=self._suggest))
		self._add_transition(Transition(current_state=States.INFORM_RESTAURANT, next_state=States.END, action=self._end))
		# Suggest ->
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.INFORM_WELCOME, action=self._inform))
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.SUGGEST, action=self._suggest))
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.INFORM_RESTAURANT, action=self._inform))
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.DESCRIBE, action=self._describe))
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.INFORM_SUGGEST, action=self._inform))
		self._add_transition(Transition(current_state=States.SUGGEST, next_state=States.END, action=self._end))
		# Inform Suggest ->
		self._add_transition(Transition(current_state=States.INFORM_SUGGEST, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.INFORM_SUGGEST, next_state=States.SUGGEST, action=self._suggest))
		self._add_transition(Transition(current_state=States.INFORM_SUGGEST, next_state=States.INFORM_RESTAURANT, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_SUGGEST, next_state=States.INFORM_SUGGEST, action=self._inform))
		self._add_transition(Transition(current_state=States.INFORM_SUGGEST, next_state=States.END, action=self._end))
		# Describe ->
		self._add_transition(Transition(current_state=States.DESCRIBE, next_state=States.WELCOME, action=self._reset))
		self._add_transition(Transition(current_state=States.DESCRIBE, next_state=States.INFORM_WELCOME, action=self._inform))
		self._add_transition(Transition(current_state=States.DESCRIBE, next_state=States.INFORM_RESTAURANT, action=self._inform))
		self._add_transition(Transition(current_state=States.DESCRIBE, next_state=States.SUGGEST, action=self._suggest))
		self._add_transition(Transition(current_state=States.DESCRIBE, next_state=States.END, action=self._end))

		self._set_state(States.WELCOME)

	
	def run(self) -> None:
		"""This function serves as the entrypoint to the dialog directing the conversation
		and switching of states by requesting input and generating the system's output."""
		user_utterance = self._dialog_initiation()
		while self._current_state != States.END:
			system_utterance = self._transition(user_utterance=user_utterance)
			print("turn index: ", self._turn_index)
			self._turn_index += 1
			user_utterance = input("system: " + system_utterance + "\nuser: ")

	def _dialog_initiation(self) -> str:
		"""Initializes dialog with opening sentence and returns user utterance."""
		print("turn index: ", self._turn_index)
		self._turn_index += 1
		greetings = "system: Hello, welcome to the Cambridge restaurant system? You can ask for restaurants by area , price range or food type . How may I help you?"
		if self._caps:
			utterance = input(f"{greetings.upper()}\nuser: ")
		else:
			utterance = input(f"{greetings}\nuser: ")
		return utterance

	def _get_indirect_matches(self, ix: int) -> List[Keyword]:
		"""Returns the keyword of the indirect matches from the last user utterance.
		
		Parameters
		----------
		ix: int
			The index of the keyword in the history list of keywords
		
		Returns
		-------
		List[Keyword]
			Returns keywords that had indirect matches
		"""
		return [key2match.keyword for key2match in self._keyword_history[ix] if key2match.matchtype == MatchType.INDIRECT]
	
	def _get_no_matches(self) -> List[Keyword]:
		"""Returns the keyword of the non-existing matches from the last user utterance."""
		return [key2match.keyword for key2match in self._keyword_history[-1] if key2match.matchtype == MatchType.NO_MATCH]

	def _request(self) -> str:
		"""Requests the user about their preferences depending on the next state"""
		if (self._next_state == States.REQUEST_AREA) | (self._next_state == States.WELCOME):
			return "What part of town do you have in mind?"
		elif self._next_state == States.REQUEST_FOOD:
			return "What kind of food would you like?"
		elif self._next_state == States.REQUEST_PRICE:
			return "What price range are you looking for?"
		else:
			return "Do you have additional requirements?"
		
	def _inform(self) -> str:
		"""Informs the user about their preferences"""
		if self._next_state in [States.INFORM_RESTAURANT,
						  		States.INFORM_SUGGEST]:
			system_response = " could be found based on the preferences: "\
							f"area={self._preferences['area']}, "\
							f"food={self._preferences['food']}," \
							f"pricerange={self._preferences['pricerange']} and "\
							f"additional preference(s)={self._additional_preference}"
			if self._next_state == States.INFORM_RESTAURANT:
				return "No restaurants" + system_response
			else:
				return "No more restaurants" + system_response
		else:
			indirect_matches = self._get_indirect_matches(ix=-1)
			no_matches = self._get_no_matches()
			system_utterance = ""
			if len(indirect_matches) > 0:
				system_utterance += "No direct match could be found for: "
				system_utterance += ", ".join(list(map(lambda feat2val: feat2val[0]+"="+feat2val[1], indirect_matches))) + ". "
				actual_matches = list(map(lambda feat2val: (feat2val[0], self._get_closest_match(*feat2val)[1]), indirect_matches))
				system_utterance += "Did you mean: " + ", ".join(list(map(lambda feat2val: feat2val[0]+"="+feat2val[1], actual_matches))) + ". "
			if len(no_matches) > 0:
				system_utterance += "No match could be found for: "
				system_utterance += ", ".join(list(map(lambda feat2val: feat2val[0]+"="+feat2val[1], no_matches)))
			return system_utterance 

	def _suggest(self) -> str:
		"""Uses the users preferences to suggest restuarants"""
		system_utterance = ""

		if len(self._restaurants) > 0:
			system_utterance += self._restaurants.restaurantname.iloc[self._restaurant_index] + \
									" is a nice place in the "
		else:
			self._restaurants = self._get_alternative()
			system_utterance = "It doesn't completely match your preferences but maybe you would like " +\
								self._restaurants.restaurantname.iloc[self._restaurant_index] + \
								". It is a nice place in the "

		system_utterance +=    self._restaurants.area.iloc[self._restaurant_index] + \
								" part of town and the prices are " + \
								self._restaurants.pricerange.iloc[self._restaurant_index]
		self._ix_suggested_restaurant = self._restaurant_index
		self._restaurant_index += 1
		return system_utterance

	def _describe(self) -> str:
		"""Describes the suggested restaurant by provind the address, postcode and phone number"""
		return "They are located at " + self._restaurants.addr.iloc[self._ix_suggested_restaurant] + \
				", " + str(self._restaurants.postcode.iloc[self._ix_suggested_restaurant]) + ". " + \
				"You can contact them via " + self._restaurants.phone.iloc[self._ix_suggested_restaurant] + "."

	def _reset(self) -> str:
		"""Resets the dialog managers' variables and restarts the conversation"""
		self.__init__(self._delay, self._caps, self._res, self._base)
		return self._request()

	def _end(self) -> str:
		"""Ends the application"""
		exit(0)

	def _load_restaurants(self) -> None:
		"""Load the restaurants from the csv file"""
		self.df_restaurants = pd.read_csv(filepath_or_buffer="data/external/restaurant_info.csv",
		delimiter=',', header=0)

	def _update_closest_matches(self):
		"""Updates the preferences with the closest matches 
		found during an earlier iteration."""
		indirect_matches = self._get_indirect_matches(-2)
		for (feat, val) in indirect_matches:
			self._preferences[feat] = self._get_closest_match(feat, val)[1]

	def _get_closest_match(self, feature: Feature, value: FeatureValue) -> Tuple[int, str]:
		"""Computes the closest match of the value in the database based on the given feature
		using the Levenshtein distance and returns either the value with the least distance
		or, in case of multiple matches with the same distance, a random value of said matches."""
		unique_matches = self.df_restaurants[feature].dropna().unique()
		L_dists = [Levenshtein.distance(value, el) \
					for el in unique_matches]
		closest_matches = sorted(zip(L_dists, unique_matches))
		# Check if multiple close matches have the same distance as 
		# the match with the shortest distance
		closest_matches_with_same_dist = [closest_match for closest_match in closest_matches\
											if closest_match[0] == closest_matches[0][0]]
		# If more than one match with shortest distance choose random
		if len(closest_matches_with_same_dist) > 1:
			return random.choice(closest_matches_with_same_dist)
		else:
			return closest_matches[0]

	def _check_if_close_match_exists(self, feature: Feature, value: FeatureValue) -> bool:
		"""Check if a close match exists"""
		closest_match = self._get_closest_match(feature, value)
		return closest_match[0] <= 3 # Check if dist is smaller than or equal to 3
		
	def _check_existance_preference(self, feature: str, value: str) -> MatchType:
		"""Check whether the preference exists in the dataset"""
		if any(self.df_restaurants[feature] == value) or value == "dontcare":
			return MatchType.DIRECT
		else:
			return MatchType.INDIRECT if self._check_if_close_match_exists(feature, value) \
			else MatchType.NO_MATCH

	def _update_preferences(self, keywords: List[Keyword]) -> List[Keyword2MatchType]:
		"""Updates the preferences of a user for keywords that exist.
		Returns list of keyword pairs alongside match type."""
		keywords2matchtype = []
		for (feature, value) in keywords:
			match_type = self._check_existance_preference(feature=feature,
																	value=value)
			if match_type.name == "DIRECT":
				# Update preferences
				self._preferences[feature] = value
			keywords2matchtype.append(Keyword2MatchType(Keyword(feature, value), match_type))
		return keywords2matchtype
	
	def _extract_keywords(self, utterance: str) -> set:
		"""Extracts the keywords from a sentence and returns the unique ones"""
		keywords = set()
		features = {"price":"pricerange","priced": "pricerange", "food": "food", "part": "area", "area": "area"}

		for n, x in enumerate(self._nlp(utterance)):

			if x.text in features.keys():
				keyword = self._nlp(utterance)[n - 1].text
				keywords.add(Keyword(features[x.text], self._check_dontcare(keyword)))

			if x.text in ["restaurant"] and self._nlp(utterance)[n - 1].pos_ == "ADJ":
				keyword = self._nlp(utterance)[n - 1].text
				if keyword in self.df_restaurants.pricerange.dropna().unique():
					keywords.add(Keyword("pricerange", self._check_dontcare(keyword)))
				else:
					keywords.add(Keyword("food", self._check_dontcare(keyword)))

			if x.text == "in" and self._nlp(utterance)[n + 1].text == "the":
				keyword = self._nlp(utterance)[n + 2].text
				keywords.add(Keyword("area", self._check_dontcare(keyword)))

			if len(self._nlp(utterance)) == 1:
				keyword = x.text
				if self._current_state == States.REQUEST_AREA:
					keywords.add(Keyword("area", self._check_dontcare(keyword)))
				if self._current_state == States.REQUEST_FOOD:
					keywords.add(Keyword("food", self._check_dontcare(keyword)))
				if self._current_state == States.REQUEST_PRICE:
					keywords.add(Keyword("pricerange", self._check_dontcare(keyword)))
			
		return list(keywords)

	def _extract_additions(self, utterance: str) -> set:
		"""Extracts the keywords from a sentence and returns the unique ones"""
		additions = set()

		for x in self._nlp(utterance):
			if x.text in ['romantic', 'touristic', 'children']:
				additions.add(x.text)
			elif x.text == 'seats':
				additions.add('assigned seats')
			
		return additions

	def _retrieve_restaurants(self) -> pd.DataFrame:
		"""Returns (if found) the restaurants that match the preferences"""

		suggestions = deepcopy(self.df_restaurants)

		if self._preferences["area"] != "dontcare":
			suggestions = suggestions.loc[(suggestions.area == self._preferences["area"])]
		if self._preferences["pricerange"] != "dontcare":
			suggestions = suggestions.loc[(suggestions.pricerange == self._preferences["pricerange"])]
		if self._preferences["food"] != "dontcare":
			suggestions = suggestions.loc[(suggestions.food == self._preferences["food"])]

		return suggestions
	
	def _get_alternative(self) -> pd.DataFrame:
		"""returns restaurants that are one preference away"""
		initial_preferences = deepcopy(self._preferences)
		alternative = deepcopy(self._restaurants)

		for preference in self._preferences:
			self._preferences[preference] = "dontcare"
			self._restaurants = self._retrieve_restaurants()
			self._inference_correction()
			self._preferences = deepcopy(initial_preferences)

			if len(self._restaurants) > 0:
				alternative = self._restaurants.drop(self._restaurants.index.to_list()[1:], axis=0)
				return alternative
			
		return alternative

	def _inference_correction(self) -> None:
		"""shrinks self.restaurants according to the current additional preferences"""
		if len(self._additional_preference) > 0:
			self._restaurants = self._retrieve_restaurants()
			for consequent in self._additional_preference:
				for restaurant in self._restaurants.iterrows():
					if self._check_inference(restaurant[1], consequent):
						pass
					else:
						i = self._restaurants[((self._restaurants.restaurantname == restaurant[1]['restaurantname']))].index
						self._restaurants = self._restaurants.drop(i)

	def _check_inference(self, restaurant: dict, consequent: str):
		"""Checks whether inferences can be made based on the restaurants and consequents."""
		defaults = {
		'romantic': ([('stay', 'long')], [('crowdedness', 'busy')]),
		'touristic': ([('pricerange', 'cheap'), ('quality', 'good')], [('food', 'romanian')]),
		'assigned seats': ([('crowdedness', 'busy')],[]),
		'children': ([],[('stay', 'long')])
		}

		prerequisites = defaults[consequent][0]
		justifications = defaults[consequent][1]

		for prerequisite in prerequisites:
			if restaurant[prerequisite[0]] == prerequisite[1]:
				pass
			else:
				return False

		for justification in justifications:
			if restaurant[justification[0]] == justification[1]:
				return False
		
		return True

	def _check_dontcare(self, feature_value: FeatureValue) -> str:
		"""checks if an keyword expresses a dontcare type"""

		if feature_value in ["any", "anywhere"]:
			return "dontcare"
		else:
			return feature_value