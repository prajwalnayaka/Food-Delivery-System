# food_sdk.OrdersApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_order_orders_order_id_delete**](OrdersApi.md#cancel_order_orders_order_id_delete) | **DELETE** /orders/{order_id} | Cancel Order
[**order_list_orders_get**](OrdersApi.md#order_list_orders_get) | **GET** /orders | Order List
[**place_order_orders_post**](OrdersApi.md#place_order_orders_post) | **POST** /orders | Place Order


# **cancel_order_orders_order_id_delete**
> Order cancel_order_orders_order_id_delete(order_id)

Cancel Order

Cancel an order

### Example


```python
import food_sdk
from food_sdk.models.order import Order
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
    api_instance = food_sdk.OrdersApi(api_client)
    order_id = 56 # int | 

    try:
        # Cancel Order
        api_response = api_instance.cancel_order_orders_order_id_delete(order_id)
        print("The response of OrdersApi->cancel_order_orders_order_id_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OrdersApi->cancel_order_orders_order_id_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **order_id** | **int**|  | 

### Return type

[**Order**](Order.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **order_list_orders_get**
> ListOrder order_list_orders_get()

Order List

### Example


```python
import food_sdk
from food_sdk.models.list_order import ListOrder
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
    api_instance = food_sdk.OrdersApi(api_client)

    try:
        # Order List
        api_response = api_instance.order_list_orders_get()
        print("The response of OrdersApi->order_list_orders_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OrdersApi->order_list_orders_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListOrder**](ListOrder.md)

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

# **place_order_orders_post**
> Order place_order_orders_post(create_order)

Place Order

Placing an order

### Example


```python
import food_sdk
from food_sdk.models.create_order import CreateOrder
from food_sdk.models.order import Order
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
    api_instance = food_sdk.OrdersApi(api_client)
    create_order = food_sdk.CreateOrder() # CreateOrder | 

    try:
        # Place Order
        api_response = api_instance.place_order_orders_post(create_order)
        print("The response of OrdersApi->place_order_orders_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OrdersApi->place_order_orders_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_order** | [**CreateOrder**](CreateOrder.md)|  | 

### Return type

[**Order**](Order.md)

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

