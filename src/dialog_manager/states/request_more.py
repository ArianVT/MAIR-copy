"""Within this document the state REQUEST_MORE and its possible transitions are stored"""

from src.dialog_manager.states.state import State, States

class RequestMore(State):
    """The REQUEST_MORE state extends the basic State by
    implementing its own logic for determining the next state"""

    def __init__(self, state_name: States) -> None:
        super(RequestMore, self).__init__(state_name)

    def determine_next_state(self, utterance: str) -> str:
        dialog_act = super().determine_next_state(utterance)
        
        additional_keywords = self.fsm._extract_additions(utterance=utterance)
        self.fsm._additional_preference = additional_keywords
        self.fsm._inference_correction()

        if dialog_act in ["inform", "request", "reqalts"]: # Due to model incorrect labelling
            if len([0 for keyword2matchtype in self.fsm._keyword_history[-1] if keyword2matchtype.matchtype.name != "DIRECT"]) > 0:
                return States.INFORM_WELCOME
            else:
                if self.fsm._additional_preference:
                    if self.fsm._restaurants.empty:
                            return States.INFORM_RESTAURANT
                    else: 
                        return States.SUGGEST
                else:
                    return States.REQUEST_MORE
        elif dialog_act == "restart":
            if self.fsm._res:
                return States.WELCOME
            else:
                return States.REQUEST_MORE
        elif dialog_act in ["bye", "thankyou"]:
            return States.END
        elif dialog_act in ["negate", "deny"]:
            if self.fsm._retrieve_restaurants().empty and self.fsm._get_alternative().empty:
                return States.INFORM_RESTAURANT
            else:
                self.fsm._restaurants = self.fsm._retrieve_restaurants() if not self.fsm._retrieve_restaurants().empty else self.fsm._get_alternative()
                return States.SUGGEST
        else:
            return States.REQUEST_MORE