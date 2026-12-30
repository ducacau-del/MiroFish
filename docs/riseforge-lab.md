# AXEL Simulation Lab — RiseForge

## Purpose
Use MiroFish to explore business assumptions for a gym-based supplement subscription in Brazil. Simulation outputs are hypotheses, not market forecasts.

## Pilot scenario
A partner gym offers monthly supplement subscriptions alongside its existing membership. Customers choose at least three products. The monthly price depends on the selected products. Delivery at the gym is the preferred option.

## Initial assumptions (unverified)
- Retail reference: BRL 185–250 per kit.
- Distributor cost hypothesis: below BRL 100 per kit.
- Historical sensitivity case: BRL 180 price, BRL 75 product cost, 300 subscribers, 10% gym commission.
- Product categories: proteins, mass gainers, vitamins and pre-workouts.

## Agents
- Gym owner: partnership value, commission, operational burden.
- Beginner member: simplicity, trust and affordability.
- Experienced member: product quality, flexibility and price comparison.
- Price-sensitive member: total cost and subscription commitment.
- Distributor: margin, inventory, payment terms and delivery.
- Competitor: reactions to subscription and bundled pricing.
- Commercial analyst: unit economics and risk.

## Experiments
Run at least 10 rounds per scenario, with identical initial conditions where feasible:
1. Individual product-based pricing vs fixed kits.
2. Gym commission at 5%, 10% and 15%.
3. Gym delivery vs direct delivery.
4. Monthly commitment vs 12-month commitment.
5. Small pilot vs broader rollout.

## Metrics
- Stated purchase intention and objections (qualitative, not measured conversion).
- Contribution per subscriber after product cost, gym commission, taxes, packaging, logistics and payment fees.
- Break-even subscriber count, given explicit fixed costs.
- Main operational and partnership risks.

## Validation
Compare simulation assumptions with a real survey of gym members, supplier quotes and a small pre-sale pilot. Keep real evidence separate from synthetic agent opinions. Do not use agents to invent market demand or financial forecasts.

## Next technical steps
- Map the simulation API and configuration generation pipeline.
- Prepare scenario seed documents and reusable agent profiles.
- Add a Portuguese RiseForge scenario template.
- Run a small test after configuring external LLM and Zep credentials.
