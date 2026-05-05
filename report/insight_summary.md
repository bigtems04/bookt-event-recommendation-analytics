# Book't Personalized Event Recommendation & Analytics Project

## 1. Project Overview

Book't is an event ticket buying and selling platform that can use data analytics to improve ticket sales, user engagement, and personalized event discovery.

This project builds a sample analytics and recommendation system using simulated Book't-style data. The goal is to show how user data, event data, ticket transactions, and app interactions can be used to recommend relevant events and generate business insights.

## 2. Project Objective

The objective of this project is to:

- Analyze user behaviour on the Book't platform
- Track event and category performance
- Segment users based on activity and spending
- Build a personalized event recommendation engine
- Generate business insights that can support product and marketing decisions

## 3. Data Used

The project uses simulated data stored in CSV files:

| Dataset | Description |
|---|---|
| users.csv | User profiles, city, age group, preferred category, and budget range |
| venues.csv | Venue details including city, venue type, and capacity |
| events.csv | Event details including category, city, price, date, venue, and fast pass availability |
| interactions.csv | User actions such as viewed, clicked, saved, shared, ignored, and purchased |
| transactions.csv | Ticket purchases, ticket type, quantity, and revenue |

## 4. Recommendation Engine

The recommendation engine uses a rule-based scoring model. Each event receives a score for each user based on how well it matches the user's profile and behaviour.

### Scoring Logic

| Condition | Score |
|---|---:|
| Event category matches user preference | +30 |
| Event city matches user city | +25 |
| Event price fits user budget | +20 |
| User purchased similar category before | +20 |
| User saved or clicked similar event before | +15 |
| Fast pass is available | +5 |
| Event is happening soon | +10 |

The system then selects the top 5 highest-scoring events for each user and saves the results in `recommendations.csv`.

## 5. Event Performance Insights

The event performance analysis tracks views, clicks, saves, shares, purchases, revenue, tickets sold, conversion rate, and capacity sold percentage.

Key outputs include:

- `event_performance.csv`
- `category_summary.csv`

These outputs help Book't identify:

- Top revenue events
- Best-selling categories
- Events with high views but low conversion
- Events with interest but no sales
- Low visibility events that may need promotion

## 6. Category Insights

Based on the sample data:

- Business events generated the highest total revenue.
- Nightlife events had strong user engagement.
- Comedy events showed a high average conversion rate.
- Music events had fewer events in the sample, but still generated sales.

This suggests that Book't can use category-level insights to decide which events to promote, which categories need more supply, and which audiences may need targeted campaigns.

## 7. User Segmentation

Users were grouped into behavioural segments based on spending, transactions, engagement, and preferences.

### User Segments

| Segment | Meaning |
|---|---|
| High Spender | Users with high total spending |
| Repeat Buyer | Users with multiple purchases |
| Interested but Not Buying | Users saving events but not purchasing |
| Highly Engaged Prospect | Users with high engagement but no purchases |
| Budget Seeker | Users with lower budget ranges |
| Social Event Lover | Users interested in music or nightlife |
| General User | Users who do not fall into the above groups |

## 8. User Segment Insights

Based on the sample data:

- High Spenders generated the most revenue.
- General Users and Budget Seekers formed a large portion of the user base.
- Interested but Not Buying users represent a conversion opportunity.
- Highly Engaged Prospects should be targeted with personalized reminders or offers.
- Social Event Lovers may respond well to nightlife, music, and fast pass promotions.

## 9. Business Recommendations for Book't

Book't can use this analytics system to:

1. Personalize the event feed for each user.
2. Promote high-conversion categories such as comedy.
3. Give premium offers to high spenders.
4. Send reminders or discounts to interested users who have not purchased.
5. Help venues understand how their events are performing.
6. Identify low-visibility events that need more promotion.
7. Track whether fast pass availability improves ticket conversion.
8. Improve user retention through better event discovery.

## 10. Future Improvements

The current recommendation engine is rule-based and explainable. Future versions can improve by adding:

- Collaborative filtering
- Machine learning recommendation models
- Real-time app behaviour tracking
- Location-based recommendations
- Push notification optimization
- A/B testing for recommendation layouts
- Fraud detection for ticket reselling
- Venue-level forecasting

## 11. Conclusion

This project shows how Book't can use data analytics to move beyond simple event listings and become a personalized event discovery platform.

By combining user behaviour, event details, ticket purchases, and recommendation scoring, Book't can improve user experience, increase ticket sales, and support better decisions for event organizers and venues.