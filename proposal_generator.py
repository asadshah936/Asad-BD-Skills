import argparse
from string import Template
from datetime import datetime

# Templates for different proposal types
TEMPLATES = {
    "transformer": Template("""
Subject: Proposal for $product_name - Transfopower Industries

Dear $client_name,

Thank you for your interest in Transfopower Industries. We are pleased to submit our proposal for the supply of $product_name.

**Technical Specifications:**
- Product: $product_name
- Capacity: $capacity
- Quantity: $quantity
- Cooling Type: $cooling
- Voltage Ratio: $voltage_ratio

**Commercial Terms:**
- Unit Price: PKR $unit_price
- Total Value: PKR $total_price
- Delivery Time: $delivery_time weeks
- Warranty: $warranty_months months standard warranty

We pride ourselves on manufacturing high-quality transformers that meet international standards (IEC/ANSI). Our facility in Lahore is equipped with state-of-the-art testing equipment to ensure reliability.

Please let us know if you require any further customization.

Best Regards,

Syed Asad Zulfiqar
Transfopower Industries Pvt Ltd
    """),
    "switchgear": Template("""
Subject: Quotation for $product_name Panels

Dear $client_name,

Ref: Your inquiry regarding $product_name.

Transfopower Industries is happy to quote for the requested Switchgear Panels.

**Scope of Supply:**
- Item: $product_name
- Quantity: $quantity units
- Protection Class: $protection_class
- Components: $components

**Offer Details:**
- Price per Unit: PKR $unit_price
- Total Investment: PKR $total_price
- Validity: 7 days

We look forward to your positive response.

Regards,

Syed Asad Zulfiqar
Transfopower Industries Pvt Ltd
    """)
}

def generate_proposal(args):
    """Generates a proposal based on arguments."""
    
    # Calculate total price
    try:
        total_price = float(args.unit_price) * int(args.quantity)
        total_price_str = f"{total_price:,.2f}"
    except ValueError:
        total_price_str = "TBD"

    data = {
        "client_name": args.client_name,
        "product_name": args.product_name,
        "quantity": args.quantity,
        "unit_price": f"{float(args.unit_price):,.2f}",
        "total_price": total_price_str,
        "delivery_time": args.delivery_time,
        "warranty_months": args.warranty,
        # Transformer specific
        "capacity": args.capacity,
        "cooling": args.cooling,
        "voltage_ratio": args.voltage,
        # Switchgear specific
        "protection_class": args.protection,
        "components": args.components
    }

    template = TEMPLATES.get(args.type)
    if not template:
        print(f"Error: Unknown template type '{args.type}'. Available: {list(TEMPLATES.keys())}")
        return

    proposal = template.safe_substitute(data)
    
    # Output
    print("-" * 40)
    print(proposal)
    print("-" * 40)
    
    # Optionally save to file
    filename = f"Proposal_{args.client_name}_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w") as f:
        f.write(proposal)
    print(f"Proposal saved to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Transfopower Proposal Generator")
    
    parser.add_argument("--type", choices=["transformer", "switchgear"], required=True, help="Type of product")
    parser.add_argument("--client_name", required=True, help="Name of the client")
    parser.add_argument("--product_name", required=True, help="Full name of the product")
    parser.add_argument("--quantity", required=True, type=int, help="Quantity required")
    parser.add_argument("--unit_price", required=True, type=float, help="Price per unit in PKR")
    parser.add_argument("--delivery_time", default="4-6", help="Delivery time in weeks")
    parser.add_argument("--warranty", default="12", help="Warranty in months")
    
    # Transformer specific
    parser.add_argument("--capacity", default="N/A", help="Capacity (e.g. 200kVA)")
    parser.add_argument("--cooling", default="ONAN", help="Cooling type")
    parser.add_argument("--voltage", default="11/0.415 kV", help="Voltage Ratio")
    
    # Switchgear specific
    parser.add_argument("--protection", default="IP54", help="Protection Class")
    parser.add_argument("--components", default="Schneider/ABB", help="Component Brand")

    args = parser.parse_args()
    generate_proposal(args)

if __name__ == "__main__":
    main()
