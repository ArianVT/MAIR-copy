"""This document stores the skelet or base of the dialog manager which is a finite state machine"""

from src.utils.data_objects import Transition
from src.dialog_manager.states.state import State, States
from src.utils.wrappers import capslock, sleeper

from typing import Dict, List

class Manager(object):
	"""The manager is a simple implementation of a FSM"""

	def __init__(self) -> None:
		"""The FSM has states to switch to and uses the transitions to understand
		to which state it should move given some user input. It keeps track of the 
		current state to decide the next state and also keeps track of the turn index
		to see how many times a transition has taken place."""
		self._states: Dict[States, State] = {}
		self._transitions: List[Transition] = []
		self._current_state: States = None
		self._turn_index: int = 0
	
	def _add_transition(self, transition: Transition) -> None:
		"""Adds a transition to the Managers list of transitions"""
		self._transitions.append(transition)

	def _add_state(self, state: State) -> None:
		"""Adds a state to the managers list of states"""
		state.fsm = self # Add FSM to each state so State can access class
		self._states[state.state_name] = state
	
	def _set_state(self, state: States):
		"""Sets the current state of the Manager"""
		self._current_state = state
	
	def _get_state(self, state:States):
		"""Retrieves the state based on the name"""
		return self._states[state]
	
	def _get_transition(self, next_state: States) -> Transition:
		"""Retrieves the transition based on the current and next state"""
		for transition in self._transitions:
			if (transition.current_state == self._current_state) & \
				(transition.next_state == next_state):
				return transition
	
	@capslock
	@sleeper
	def _transition(self, user_utterance: str) -> str:
		"""Uses the users input to determine the next state and 
		returns a response based on the transition"""
		current_state = self._get_state(state=self._current_state)
		self._next_state = current_state.determine_next_state(utterance=user_utterance)
		transition = self._get_transition(next_state=self._next_state)
		system_utterance = transition.action()
		self._set_state(state=self._next_state)
		return system_utterance