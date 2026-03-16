import logging
from src.agents.enterprise_agent import OCIEnterpriseAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting OCI GenAI Enterprise Orchestrator...")
    agent = OCIEnterpriseAgent()
    query = "Analyze the impact of supply chain disruptions on Q3 Oracle DB performance."
    result = agent.run(query)
    print(f"Agent Result: {result['response']}")

if __name__ == "__main__":
    main()
