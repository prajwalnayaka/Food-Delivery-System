# food_sdk.RestaurantsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_restaurants_restaurants_post**](RestaurantsApi.md#add_restaurants_restaurants_post) | **POST** /restaurants | Add Restaurants
[**list_restaurants_restaurants_get**](RestaurantsApi.md#list_restaurants_restaurants_get) | **GET** /restaurants | List Restaurants


# **add_restaurants_restaurants_post**
> Restaurant add_restaurants_restaurants_post(create_restaurant)

Add Restaurants

Adding new restaurants to the database

### Example


```python
import food_sdk
from food_sdk.models.create_restaurant import CreateRestaurant
from food_sdk.models.restaurant import Restaurant
from food_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = food_sdk.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with food_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = food_sdk.RestaurantsApi(api_client)
    create_restaurant = food_sdk.CreateRestaurant() # CreateRestaurant | 

    try:
        # Add Restaurants
        api_response = api_instance.add_restaurants_restaurants_post(create_restaurant)
        print("The response of RestaurantsApi->add_restaurants_restaurants_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RestaurantsApi->add_restaurants_restaurants_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_restaurant** | [**CreateRestaurant**](CreateRestaurant.md)|  | 

### Return type

[**Restaurant**](Restaurant.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_restaurants_restaurants_get**
> ListRestaurant list_restaurants_restaurants_get()

List Restaurants

### Example


```python
import food_sdk
from food_sdk.models.list_restaurant import ListRestaurant
from food_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = food_sdk.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with food_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = food_sdk.RestaurantsApi(api_client)

    try:
        # List Restaurants
        api_response = api_instance.list_restaurants_restaurants_get()
        print("The response of RestaurantsApi->list_restaurants_restaurants_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RestaurantsApi->list_restaurants_restaurants_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListRestaurant**](ListRestaurant.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

