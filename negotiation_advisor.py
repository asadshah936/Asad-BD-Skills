import argparse

def analyze_deal(cost_price, offer_price, target_margin=0.20, min_margin=0.10):
    """
    Analyzes a deal based on cost, offer, and margin targets.
    Returns a recommendation and a draft response.
    """
    margin = (offer_price - cost_price) / offer_price
    margin_percent = margin * 100
    
    print(f"--- Deal Analysis ---")
    print(f"Cost: {cost_price:,.2f}")
    print(f"Offer: {offer_price:,.2f}")
    print(f"Margin: {margin_percent:.2f}%")
    print(f"Target Margin: {target_margin*100}%")
    print(f"Min Margin: {min_margin*100}%")
    print("-" * 20)

    if margin >= target_margin:
        recommendation = "ACCEPT"
        strategy = "The offer is good and meets our profitability targets. Close the deal."
        response = """
Dear Client,

We have reviewed your offer and are pleased to accept the proposed price of PKR {:,.2f}.
We will proceed with the order processing immediately.

Regards,
Syed Asad Zulfiqar
        """.format(offer_price)
        
    elif margin >= min_margin:
        recommendation = "NEGOTIATE"
        strategy = "The offer is profitable but below target. Try to upsell or ask for better payment terms (e.g., 100% advance)."
        counter_price = cost_price / (1 - target_margin)
        response = """
Dear Client,

Thank you for your offer. While we value your business, the price of PKR {:,.2f} is slightly below our standard rates for this specification.
We can agree to this price if payment terms are 100% advance. Alternatively, our standard price is PKR {:,.2f}.

Let us know what works for you.

Regards,
Syed Asad Zulfiqar
        """.format(offer_price, counter_price)
        
    else:
        recommendation = "REJECT / WALK AWAY"
        strategy = "The offer is below minimum acceptable margin. Do not accept unless there is a strategic reason."
        counter_price = cost_price / (1 - min_margin)
        response = """
Dear Client,

Thank you for the offer. Unfortunately, we cannot meet the price of PKR {:,.2f} due to current raw material costs.
The best we can offer for this specification is PKR {:,.2f}.

We hope you understand our position and look forward to finding a middle ground.

Regards,
Syed Asad Zulfiqar
        """.format(offer_price, counter_price)

    return recommendation, strategy, response

def main():
    parser = argparse.ArgumentParser(description="Transfopower Negotiation Advisor")
    
    parser.add_argument("--cost", required=True, type=float, help="Total Cost of the product/project")
    parser.add_argument("--offer", required=True, type=float, help="Client's Offer Price")
    parser.add_argument("--target_margin", default=0.20, type=float, help="Target Margin (decimal, e.g. 0.20 for 20%)")
    parser.add_argument("--min_margin", default=0.10, type=float, help="Minimum Acceptable Margin (decimal)")

    args = parser.parse_args()
    
    rec, strat, resp = analyze_deal(args.cost, args.offer, args.target_margin, args.min_margin)
    
    print(f"RECOMMENDATION: {rec}")
    print(f"STRATEGY: {strat}")
    print("\n--- DRAFT RESPONSE ---")
    print(resp)
    print("-" * 22)

if __name__ == "__main__":
    main()
