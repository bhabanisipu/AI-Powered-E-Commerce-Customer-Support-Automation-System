import json

from pathlib import Path
from src.state import CustomerSupportState


BASE_DIR = Path(__file__).resolve().parent.parent

PRODUCTS_FILE = BASE_DIR / "data" / "products.json"


def load_products():

    try:
        if not PRODUCTS_FILE.exists():
            raise FileNotFoundError(
                f"Products file not found: {PRODUCTS_FILE}"
            )

        with open(
            PRODUCTS_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            products = json.load(file)

        return products

    except json.JSONDecodeError as error:

        raise ValueError(
            f"Invalid JSON format in products.json: {error}"
        ) from error

    except Exception as error:

        raise RuntimeError(
            f"Failed to load products: {error}"
        ) from error



def product_enquiry(state: CustomerSupportState):

    try:

        user_query = state["user_query"]

        query_lower = user_query.casefold()

        products = load_products()

        matched_products = []

        for product in products:

            product_name = product["product_name"].casefold()
            brand = product["brand"].casefold()
            category = product["category"].casefold()

            if (
                product_name in query_lower
                or brand in query_lower
                or category in query_lower
                or category.rstrip("s") in query_lower
            ):

                matched_products.append(product)

        # No matching product
        if not matched_products:

            return {
                "product_information": (
                    "I could not identify the product you are asking about. "
                    "Please provide the product name or brand."
                )
            }

        # Multiple matching products
        if len(matched_products) > 1:

            product_information = (
                "I found multiple matching products:\n\n"
            )

            for product in matched_products:

                product_information += f"""
                Product: {product['product_name']}
                Brand: {product['brand']}
                Category: {product['category']}
                Price: ₹{product['price']}
                Stock Available: {product['stock']}

                """

            product_information += (
                "Please tell me which product you want to know more about."
            )

            return {
                "product_information": product_information.strip()
            }

        # Single matching product
        product = matched_products[0]

        product_information = f"""
        Product ID: {product['product_id']}
        Product Name: {product['product_name']}
        Brand: {product['brand']}
        Category: {product['category']}
        Price: ₹{product['price']}
        Stock Available: {product['stock']}
        Customer Rating: {product['rating']}/5

        Description: {product['description']}
        """

        return {
            "product_information": product_information.strip()
        }

    except Exception as error:

        raise RuntimeError(
            f"Product enquiry failed: {error}"
        ) from error
