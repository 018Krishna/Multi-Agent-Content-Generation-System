import json
import uuid
import random
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional
from enum import Enum

@dataclass
class ProductModel:
    id: str
    name: str
    concentration: str
    skin_type: List[str]
    ingredients: List[str]
    benefits: List[str]
    usage_instructions: str
    side_effects: str
    price: float
    currency: str
@dataclass
class GeneratedPage:
    page_type: str
    content: Dict[str, Any]
class ContentLogic:
    @staticmethod
    def generate_slug(name: str) -> str:
        """Converts product name to SEO-friendly slug."""
        return name.lower().replace(" ", "-")
    @staticmethod
    def format_currency(amount: float, currency: str) -> str:
        """Standardizes price formatting."""
        return f"{currency}{amount:,.2f}"
    @staticmethod
    def classify_safety_level(side_effects: str) -> str:
        """Heuristic logic to determine safety flags."""
        lower = side_effects.lower()
        if "burn" in lower or "severe" in lower:
            return "High Caution"
        elif "tingling" in lower or "redness" in lower:
            return "Moderate Caution"
        return "General Safety"
    @staticmethod
    def extract_ingredient_benefits(ingredients: List[str]) -> List[str]:
        """Simulates extracting specific knowledge about ingredients."""
        knowledge_base = {
            "Vitamin C": "Antioxidant protection",
            "Hyaluronic Acid": "Deep hydration",
            "Retinol": "Anti-aging",
            "Salicylic Acid": "Acne control"
        }
        return [f"{ing}: {knowledge_base.get(ing, 'Active formatting')}" for ing in ingredients]

class Templates:
    @staticmethod
    def faq_schema(product_name: str, qa_list: List[Dict]) -> Dict:
        return {
            "meta": {
                "type": "faq_page",
                "title": f"Frequently Asked Questions about {product_name}",
                "generated_at": "ISO-TIMESTAMP-NOW"
            },
            "structured_data": {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": qa_list
            }
        }

    @staticmethod
    def product_page_schema(product: ProductModel, derived_insights: Dict) -> Dict:
        return {
            "meta": {
                "title": f"Buy {product.name} | Best Serum for {', '.join(product.skin_type)}",
                "slug": ContentLogic.generate_slug(product.name)
            },
            "hero_section": {
                "headline": f"Experience the power of {product.concentration}",
                "subheadline": f"Targeting {', '.join(product.benefits)}",
                "cta_price": ContentLogic.format_currency(product.price, product.currency)
            },
            "details_section": {
                "ingredients_breakdown": ContentLogic.extract_ingredient_benefits(product.ingredients),
                "safety_profile": derived_insights.get("safety_level"),
                "usage_guide": product.usage_instructions
            }
        }

    @staticmethod
    def comparison_schema(hero: ProductModel, challenger: ProductModel) -> Dict:
        return {
            "title": f"{hero.name} vs. {challenger.name}: Which is right for you?",
            "comparison_matrix": {
                "price": {
                    hero.name: ContentLogic.format_currency(hero.price, hero.currency),
                    challenger.name: ContentLogic.format_currency(challenger.price, challenger.currency),
                    "winner": hero.name if hero.price < challenger.price else challenger.name
                },
                "concentration": {
                    hero.name: hero.concentration,
                    challenger.name: challenger.concentration
                },
                "ingredients": {
                    hero.name: hero.ingredients,
                    challenger.name: challenger.ingredients
                }
            },
            "verdict": f"Choose {hero.name} for {hero.skin_type[0]} skin, or {challenger.name} for a stronger concentration."
        }
class BaseAgent:
    def __init__(self, name: str):
        self.name = name
        self.memory = {}

    def log(self, message: str):
        print(f"[{self.name.upper()}]: {message}")

class DataIngestAgent(BaseAgent):
    """
                    Role: Parse raw unstructured/semi-structured data into the ProductModel.
    """
    def process(self, raw_data: Dict) -> ProductModel:
        self.log("Normalizing raw data...")
        
        raw_price = raw_data.get("Price", "0")
        currency = raw_price[0] if raw_price[0] in ['₹', '$', '€'] else '$'
        price_val = float(''.join(filter(str.isdigit, raw_price)))

        
        skin_types = [x.strip() for x in raw_data.get("Skin Type", "").split(",")]
        ingredients = [x.strip() for x in raw_data.get("Key Ingredients", "").split(",")]
        benefits = [x.strip() for x in raw_data.get("Benefits", "").split(",")]

        return ProductModel(
            id=str(uuid.uuid4())[:8],
            name=raw_data.get("Product Name"),
            concentration=raw_data.get("Concentration"),
            skin_type=skin_types,
            ingredients=ingredients,
            benefits=benefits,
            usage_instructions=raw_data.get("How to Use"),
            side_effects=raw_data.get("Side Effects"),
            price=price_val,
            currency=currency
        )

class IdeationAgent(BaseAgent):
    """
                        Role: Brainstorm questions based on specific data triggers.
    """
    def generate_questions(self, product: ProductModel) -> List[Dict[str, str]]:
        self.log("Brainstorming 15 user questions based on data attributes...")
        questions = []
        
        
        questions.append({"q": f"When should I apply {product.name}?", "a": f"It is best used as directed: {product.usage_instructions}."})
        questions.append({"q": "Can I use this with sunscreen?", "a": "Yes, apply it before sunscreen."})
        questions.append({"q": "How many drops do I need?", "a": "2-3 drops is the recommended dosage."})
        questions.append({"q": "Is this safe for sensitive skin?", "a": f"Please note: {product.side_effects}."})
        questions.append({"q": "Will it burn?", "a": f"Some users experience {product.side_effects.lower()}."})
        questions.append({"q": "Is it non-comedogenic?", "a": f"It is designed for {', '.join(product.skin_type)} skin types."})
        questions.append({"q": "What is the active concentration?", "a": f"It contains {product.concentration}."})
        questions.append({"q": "Does it contain Vitamin C?", "a": "Yes, it is a key ingredient."})
        questions.append({"q": "What are the key ingredients?", "a": f"The main actives are {', '.join(product.ingredients)}."})
        questions.append({"q": "Will this help with dark spots?", "a": "Yes, one of the primary benefits is fading dark spots."})
        questions.append({"q": "Does it brighten skin?", "a": "Yes, brightening is a core benefit."})
        questions.append({"q": "How long to see results?", "a": "Results vary, but consistent use highlights the benefit of {product.benefits[0].lower()}."})
        questions.append({"q": "How much does it cost?", "a": f"The retail price is {ContentLogic.format_currency(product.price, product.currency)}."})
        questions.append({"q": "Is it expensive?", "a": "It is competitively priced for a 10% concentration serum."})
        questions.append({"q": "Where can I buy it?", "a": "Available on our official website and authorized retailers."})

        return questions

class CompetitorAgent(BaseAgent):
    """
          Role: Invent a fictional product strictly for comparison purposes.
    """
    def create_rival(self) -> ProductModel:
        self.log("Fabricating competitor 'Product B'...")
        return ProductModel(
            id="rival_01",
            name="DermaGlow Pure",
            concentration="15% Vitamin C",
            skin_type=["Oily"],
            ingredients=["Vitamin C", "Ferulic Acid"],
            benefits=["Aggressive Brightening"],
            usage_instructions="Apply at night only",
            side_effects="High irritation potential",
            price=899.0,
            currency="₹"
        )
class PublishingAgent(BaseAgent):
    """
    Role: Assemble data pieces into the final JSON Templates.
    """
    def assemble_faq(self, product: ProductModel, qa_list: List[Dict]) -> str:
        self.log("Assembling FAQ Page...")
        data = Templates.faq_schema(product.name, qa_list)
        return json.dumps(data, indent=2)
    def assemble_product_page(self, product: ProductModel) -> str:
        self.log("Assembling Product Description Page...")
        insights = {
            "safety_level": ContentLogic.classify_safety_level(product.side_effects)
        }
        data = Templates.product_page_schema(product, insights)
        return json.dumps(data, indent=2)
    def assemble_comparison(self, hero: ProductModel, rival: ProductModel) -> str:
        self.log("Assembling Comparison Page...")
        data = Templates.comparison_schema(hero, rival)
        return json.dumps(data, indent=2)
class AutomationSystem:
    def __init__(self):
        self.ingest_agent = DataIngestAgent("Ingest")
        self.ideation_agent = IdeationAgent("Ideation")
        self.competitor_agent = CompetitorAgent("Rivalry")
        self.publisher = PublishingAgent("Publisher")

    def run(self, raw_data: Dict):
        print("--- SYSTEM START ---\n")
        product_model = self.ingest_agent.process(raw_data)
        questions = self.ideation_agent.generate_questions(product_model)
        rival_product = self.competitor_agent.create_rival()
        faq_json = self.publisher.assemble_faq(product_model, questions)
        pdp_json = self.publisher.assemble_product_page(product_model)
        cmp_json = self.publisher.assemble_comparison(product_model, rival_product)
        print("\n--- GENERATION COMPLETE ---\n")
        
        return {
                              "faq.json": faq_json,
                      "product_page.json": pdp_json,
                           "comparison_page.json": cmp_json
        }



if __name__ == "__main__":
   
    raw_input = {
               "Product Name": "GlowBoost Vitamin C Serum",
         "Concentration": "10% Vitamin C",
              "Skin Type": "Oily, Combination",
        "Key Ingredients": "Vitamin C, Hyaluronic Acid",
                "Benefits": "Brightening, Fades dark spots",
           "How to Use": "Apply 2–3 drops in the morning before sunscreen",
        "Side Effects": "Mild tingling for sensitive skin",
        "Price": "₹699"
    }

   
    system = AutomationSystem()

    artifacts = system.run(raw_input)


    print("\nFile: faq.json")
    print(artifacts["faq.json"])
    print("\nFile: product_page.json")
    print(artifacts["product_page.json"])
    print("\nFile: comparison_page.json")
    print(artifacts["comparison_page.json"])