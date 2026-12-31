from pprint import pprint

from food_sdk.food_sdk import Configuration, ApiClient, OrdersApi, RestaurantsApi, CreateRestaurant

configuration = Configuration(host="http://localhost:8000")

with ApiClient(configuration) as api_client:
    api_instance = RestaurantsApi(api_client)


    try:
        api_response = api_instance.list_of_restaurants()
        pprint(api_response)
    except Exception as e:
        print(e)