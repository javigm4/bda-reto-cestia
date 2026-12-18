# Alerts

Status: done
<!-- Write one: done | skipped | done with my second service -->

Service: Honeycomb

## The alert

<!-- If you skip the alert, write — in each line. -->

- Condition (what does the alert watch?): the number of 'payment_failed' events in the dataset "cestia".
- Threshold and time window: more than 25 failed in the last 15 minutes. Honeycomb checks it every 5 minutes
- Who gets the alert, and how (email, Slack…): me, by email. The email says to check the payment provider in the board Cestia.
- Why this threshold (no alert on a normal day): on a normal day ('make traffic') about 15 payments fail. When Bizum is down ('make incident') 34 or more fail, so 25 is between them. The 15-minute window always contains the full incident (about 7 minutes). Weak point: it is a count, not a ratio. On a day with twice as many customers, a normal day could pass 25 and start the alert. A ratio (failed / all payments) does not depend on the number of customers.

## Alerts in the paid plan

<!-- If your service has alerts in the free plan, write — in each line. -->

- The cheapest plan with alerts, and its price: - (free alerts)
- How you make the alert in that plan (short steps, from the documentation): -
