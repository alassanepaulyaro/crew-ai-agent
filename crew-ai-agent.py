import os
from dotenv import load_dotenv
from crewai import Agent, Crew, Process, Task, LLM
from crewai_tools import SerperDevTool

# Load environment variables
load_dotenv()

def choose_provider():
    """
    Interactive prompt to choose LLM provider at startup.
    Returns the selected provider name.
    """
    print("\n" + "="*60)
    print("CrewAI Multi-Provider Setup")
    print("="*60)
    print("\nAvailable LLM Providers:")
    print("  1. Ollama (Local - Free)")
    print("  2. Groq (Cloud - Fast, Free Tier)")
    print("  3. OpenAI (Cloud - Powerful, Paid)")
    print("  4. Use .env setting (Current: {})".format(os.getenv("LLM_PROVIDER", "ollama")))
    print("-"*60)

    while True:
        choice = input("\nSelect provider (1-4) or press Enter for default [4]: ").strip()

        if choice == "" or choice == "4":
            return os.getenv("LLM_PROVIDER", "ollama").lower()
        elif choice == "1":
            return "ollama"
        elif choice == "2":
            return "groq"
        elif choice == "3":
            return "openai"
        else:
            print("[ERROR] Invalid choice. Please enter 1, 2, 3, or 4.")

def get_llm(provider=None):
    """
    Initialize and return the appropriate LLM based on the provider setting.
    Supports: ollama, groq, openai

    Args:
        provider: Optional provider name. If None, uses environment variable.
    """
    if provider is None:
        provider = os.getenv("LLM_PROVIDER", "ollama").lower()
    else:
        provider = provider.lower()

    if provider == "ollama":
        model = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        print(f"Using Ollama with model: {model}")
        return LLM(
            model=f"ollama/{model}",
            base_url=base_url
        )

    elif provider == "groq":
        model = os.getenv("GROQ_MODEL", "llama3-70b-8192")
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is required when using Groq provider")
        print(f"Using Groq with model: {model}")
        os.environ["GROQ_API_KEY"] = api_key
        return LLM(model=f"groq/{model}")

    elif provider == "openai":
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY is required when using OpenAI provider")
        print(f"Using OpenAI with model: {model}")
        os.environ["OPENAI_API_KEY"] = api_key
        return LLM(model=f"openai/{model}")

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}. Choose from: ollama, groq, openai")

def create_agents(llm):
    """
    Create and return the researcher and writer agents with the specified LLM.

    Args:
        llm: The LLM instance to use for the agents

    Returns:
        tuple: (researcher, writer) agents
    """
    researcher = Agent(
        role="AI & Agentic Systems Research Specialist",
        goal="Deep-dive research into the evolution of AI agents, multi-agent systems, and agentic AI architectures in 2024-2025",
        backstory="""You are a leading researcher specializing in agentic AI systems. With a PhD in AI and
        years of experience tracking the evolution from static AI models to autonomous agents, you have
        a keen eye for identifying breakthrough developments in:
        - Agentic frameworks (AutoGPT, BabyAGI, CrewAI, LangGraph, Semantic Kernel)
        - Multi-agent collaboration patterns
        - Tool-use and function-calling advancements
        - Agent memory systems and reasoning capabilities
        - Real-world agent deployments and use cases
        You're known for synthesizing complex technical concepts into actionable insights.""",
        verbose=True,
        tools=[SerperDevTool()],
        llm=llm,
    )

    writer = Agent(
        role="Technical Content Architect & AI Trends Communicator",
        goal="Transform complex agentic AI research into compelling, technically accurate, and insightful content for AI practitioners and decision-makers",
        backstory="""You are an award-winning technical writer who bridges the gap between cutting-edge
        AI research and practical understanding. Your background in software engineering and AI gives you
        the credibility to explain complex agentic systems, while your storytelling skills make the content
        engaging and memorable. You excel at:
        - Creating narrative arcs that highlight the evolutionary journey of AI agents
        - Using concrete examples and case studies
        - Explaining technical concepts without oversimplification
        - Identifying practical implications and future trends
        Your articles are regularly featured in top AI publications and shared widely by practitioners.""",
        verbose=True,
        tools=[SerperDevTool()],
        llm=llm,
    )

    return researcher, writer

def create_tasks(researcher, writer):
    """
    Create and return the tasks for the agents.

    Args:
        researcher: The researcher agent
        writer: The writer agent

    Returns:
        tuple: (task1, task2) tasks
    """
    task1 = Task(
        description="""Conduct comprehensive research on the evolution of agentic AI and multi-agent systems
        in 2024-2025. Your research should cover:

    1. **Agentic Framework Evolution**:
       - Major frameworks (AutoGPT, CrewAI, LangGraph, Semantic Kernel, AutoGen, etc.)
       - Key architectural patterns and design principles
       - Comparative advantages and use cases

    2. **Multi-Agent Systems**:
       - Collaboration patterns (hierarchical, sequential, parallel)
       - Communication protocols and coordination mechanisms
       - Real-world applications and case studies

    3. **Technical Breakthroughs**:
       - Advanced reasoning capabilities (ReAct, Chain-of-Thought, Tree of Thoughts)
       - Tool-use and function-calling improvements
       - Memory systems (short-term, long-term, episodic)
       - Planning and execution strategies

    4. **Industry Adoption**:
       - Enterprise use cases and deployments
       - Vertical-specific applications (customer service, software development, research, etc.)
       - ROI and business impact metrics

    5. **Challenges and Future Directions**:
       - Current limitations and bottlenecks
       - Safety and alignment considerations
       - Emerging trends for 2025 and beyond

    Provide specific examples, statistics, and concrete implementations wherever possible.""",
    expected_output="""A comprehensive research report structured as:
    - Executive Summary (3-5 key findings)
    - Detailed findings for each research area with bullet points
    - Notable examples and case studies
    - Key statistics and metrics
    - Future outlook and predictions

    Format: Well-organized bullet points with clear headers and sub-sections.""",
        agent=researcher,
    )

    task2 = Task(
        description="""Based on the research findings, create an in-depth, technical yet accessible article
        titled: "The Agentic AI Revolution: How Autonomous Agents Are Reshaping AI in 2024-2025"

        Your article should:
        1. Open with a compelling hook that illustrates the shift from static AI to autonomous agents
        2. Explain the evolution journey - from ChatGPT to agentic systems
        3. Deep-dive into the key frameworks and their unique approaches
        4. Showcase real-world applications with concrete examples
        5. Discuss the technical innovations enabling agent capabilities
        6. Address challenges, limitations, and ethical considerations
        7. Paint a vision of the agentic AI future
        8. Conclude with actionable takeaways for practitioners

        Writing style:
        - Technical but approachable
        - Use analogies and examples to clarify complex concepts
        - Include specific framework names, companies, and use cases
        - Balance optimism with realistic assessment of limitations
        - Structure with clear headers and logical flow""",
        expected_output="""A publication-ready article of 1500-2000 words with:
        - Engaging title and subtitle
        - Clear section headers
        - Introduction (2-3 paragraphs)
        - 5-7 main body sections
        - Conclusion with key takeaways
        - Technical accuracy combined with narrative storytelling

        Format: Full article in markdown with proper formatting.""",
        agent=writer,
    )

    return task1, task2

if __name__ == "__main__":
    # Interactive provider selection
    selected_provider = choose_provider()

    # Initialize LLM with selected provider
    llm = get_llm(selected_provider)

    # Create agents with the selected LLM
    researcher, writer = create_agents(llm)

    # Create tasks for the agents
    task1, task2 = create_tasks(researcher, writer)

    # Create the crew
    crew = Crew(
        agents=[researcher, writer],
        tasks=[task1, task2],
        process=Process.sequential,
        verbose=True,
    )

    print("\n" + "="*50)
    print("Starting CrewAI Research and Writing Task")
    print("="*50 + "\n")

    result = crew.kickoff()

    print("\n" + "="*50)
    print("Final Result:")
    print("="*50)
    print(result)
