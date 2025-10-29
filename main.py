import pandas as pd

def csv_agg(filepath = 'transactions.csv', output_filepath = 'top_customers.json'):
	
	df=pd.read_csv(filepath)
	
	df_grouped = df.groupby('customer_id')[['amount']].sum().reset_index() #aggregate
	
	df_grouped_sorted = df_grouped.sort_values(by = ['amount'], ascending=False) # sort agged output
	
	df_grouped_sorted_top5 = df_grouped_sorted.head(5) #grab top five 
	
	df_grouped_sorted_top5_renamed = df_grouped_sorted_top5.rename(columns={'amount':"total_spend"}) #rename column
	
	json_str_out = df_grouped_sorted_top5_renamed.to_json(orient="records") # Pandas to_json functionality is perfect for the desired output format
	
	with open(output_filepath, 'w') as fobj: # write output to file with a context manager
		fobj.write(json_str_out)
	return None

if __name__ == "__main__":
	csv_agg()
	