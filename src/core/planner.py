from langchain_core.messages import HumanMessage, AIMessage
from src.agents.travel_agent import agent 
from src.utils.logger import get_logger 
from src.utils.custom_expection import CustomException


logger = get_logger(__name__)


class TravelPlanner:
    def __init__(self):
        self.messages = []
        logger.info("Travel Planner Initialized")

        def create_itinerary(
                self,
                city:str,
                days:int,
                interests:list[str],
                style: str,
                pace: str,
                month: str| None = None 

        ):
            try:
                user_prompt = f""" 
                plan a {days}-day trip to {city}

                interests:{', '.join(interests)}
                travel Style: {style}
                pace :{pace}
                Month : {month or 'Any'}

                provide a detailed itinerary
                """

                self.messages.append(HumanMessage(content=user_prompt))

                response =agent.invoke({"messages":self.messages})

                final_answer =response["messages"][-1].content
                self.messages.append(AIMessage(content=final_answer))

                return final_answer


            except Exception as e:
                logger.error(f"planner error : {e}")
                raise CustomException("Failed to generate itinerary", e)