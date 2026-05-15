# Task 2 EDA Report

## Descriptive Statistics
| index | Customer_ID | Age | Salary | Purchase_Amount | Tenure_Days | Purchase_to_Salary_Ratio |
| --- | --- | --- | --- | --- | --- | --- |
| count | 10.0 | 10.0 | 10.0 | 10.0 | 10.0 | 10.0 |
| mean | 5.5 | 29.6 | 48600.0 | 2680.0 | 1740.1 | 0.06 |
| std | 3.03 | 5.04 | 10885.26 | 569.21 | 397.64 | 0.01 |
| min | 1.0 | 22.0 | 30000.0 | 1500.0 | 1182.0 | 0.03 |
| 25% | 3.25 | 27.25 | 43500.0 | 2550.0 | 1461.5 | 0.05 |
| 50% | 5.5 | 29.0 | 48000.0 | 2800.0 | 1658.5 | 0.06 |
| 75% | 7.75 | 30.75 | 51500.0 | 2975.0 | 1956.25 | 0.07 |
| max | 10.0 | 40.0 | 70000.0 | 3500.0 | 2482.0 | 0.08 |

## Categorical Summary
| Gender | Count |
| --- | --- |
| Female | 5 |
| Male | 5 |

## Key Visualizations
- `figures/purchase_distribution.png`: Shows most purchases are clustered around the middle of the sample range.
- `figures/avg_purchase_by_gender.png`: Compares average purchase value by gender.
- `figures/salary_vs_purchase.png`: Shows the relationship between salary and purchase amount.
- `figures/correlation_heatmap.png`: Summarizes relationships among numeric fields.

## SQL Business Question Results

### Top Customers By Purchase
| Customer_ID | Name | Purchase_Amount |
| --- | --- | --- |
| 6 | Frank | 3500.0 |
| 9 | Ian | 3100.0 |
| 2 | Bob | 3000.0 |
| 10 | Jane | 2900.0 |
| 4 | David | 2800.0 |

### Average Purchase By Gender
| Gender | Avg_Purchase | Customer_Count |
| --- | --- | --- |
| Male | 2980.0 | 5 |
| Female | 2380.0 | 5 |

### Salary Band Performance
| Salary_Band | Customers | Avg_Purchase |
| --- | --- | --- |
| High | 2 | 3150.0 |
| Low | 3 | 2633.33 |
| Medium | 5 | 2520.0 |

### Join Year Trend
| Join_Year | Customers_Joined | Avg_Purchase |
| --- | --- | --- |
| 2019 | 1 | 2800.0 |
| 2020 | 2 | 2600.0 |
| 2021 | 3 | 3200.0 |
| 2022 | 3 | 2133.33 |
| 2023 | 1 | 2800.0 |

### Tenure Purchase Relationship
| Tenure_Segment | Customers | Avg_Purchase |
| --- | --- | --- |
| Recent | 1 | 2800.0 |
| Long-term | 4 | 2775.0 |
| Established | 5 | 2580.0 |

## Insights
- Salary and purchase amount have a correlation of `0.52`, indicating a strong positive relationship in this small sample.
- Higher salary-band customers show stronger average purchase value.
- Customer tenure can be used with purchase value to prioritize retention and upsell outreach.