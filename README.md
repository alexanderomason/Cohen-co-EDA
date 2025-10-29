# Cohen-co-EDA
Cohen &amp; Co exploratory data analysis -- technical assessment 

In this repo we have my submission to option 1 of the Cohen&Co Technical assesment.

The code contained, ie in main.py, is fairly well documented, but is also self explainatory. The output/result of running main.py is that a json file called "top_customers.json" is writen. This file contains the top five customers with respect to total spend. 

To test that this code works one could run the following bash in which main.py is run, and then the contents of top_customers.json is piped to jq which provides a nicely formatted output.



```bash
python3.13 main.py ; cat top_customers.json | jq
```

which should output:

```
[
  {
    "customer_id": 105,
    "total_spend": 445.0
  },
  {
    "customer_id": 108,
    "total_spend": 440.0
  },
  {
    "customer_id": 103,
    "total_spend": 278.3
  },
  {
    "customer_id": 109,
    "total_spend": 125.0
  },
  {
    "customer_id": 106,
    "total_spend": 123.0
  }
]
```
