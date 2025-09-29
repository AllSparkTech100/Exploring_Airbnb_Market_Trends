import pandas as pd
import numpy as np

# Begin coding here ...
# Use as many cells as you like

airbnb_csv_df = pd.read_csv('data/airbnb_price.csv')
# airbnb_csv_df.head(5)

airbnb_tsv_df = pd.read_csv('data/airbnb_last_review.tsv', sep='\t')
# airbnb_tsv_df.head(5)

airbnb_xls_df = pd.read_excel('data/airbnb_room_type.xlsx')
# airbnb_xls_df.head(5)

airbnb_merged_df = pd.merge(airbnb_csv_df, airbnb_tsv_df, on='listing_id')
airbnb_merged_sec_df = pd.merge(airbnb_merged_df, airbnb_xls_df, on='listing_id')
airbnb_merged_sec_df.head(10)

#converts to datetime format
airbnb_merged_sec_df['last_review'] = pd.to_datetime(airbnb_merged_sec_df['last_review'], format='%B %d %Y')

#earliest review dates
earliest_date = airbnb_merged_sec_df['last_review'].min()
earliest_date

# most recent review dates
recent_review = airbnb_merged_sec_df['last_review'].max()
recent_review

#private rooms
#convert to lower case
airbnb_merged_sec_df['room_type'] = airbnb_merged_sec_df['room_type'].str.lower()
private_rooms = airbnb_merged_sec_df[airbnb_merged_sec_df['room_type'] == 'private room' ].shape[0]
private_rooms

#average price of listings
#convert price to number, removing the dollar from each value
airbnb_merged_sec_df['price_clean'] = airbnb_merged_sec_df['price'].str.replace(' dollars', '').astype(float)
average_price_listings = airbnb_merged_sec_df['price_clean'].mean()
average_price_listings

#dataFrame with 4 solution values
review_dates = pd.DataFrame({
    'first_reviewed' : [earliest_date],
    'last_reviewed' : [recent_review],
    'nb_private_rooms' : [private_rooms],
    'avg_price' : [average_price_listings]
})

print(review_dates)
