from app.models.product import Product


def main():

    product1 = Product(
        product_id=101,
        name="Laptop",
        price=50000,
        quantity=10
    )

    try:

        product1.remove_stock(20)

    except ValueError as error:

        print(f"Operation failed: {error}")

    finally:

        print("\nCurrent Product Details")
        product1.display_product()


if __name__ == "__main__":
    main()