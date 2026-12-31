# CreateOrder

Sent by the user

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**restaurant_id** | **int** |  | 
**user_name** | **str** |  | 
**idempotency_key** | **str** |  | [optional] 

## Example

```python
from food_sdk.models.create_order import CreateOrder

# TODO update the JSON string below
json = "{}"
# create an instance of CreateOrder from a JSON string
create_order_instance = CreateOrder.from_json(json)
# print the JSON string representation of the object
print(CreateOrder.to_json())

# convert the object into a dict
create_order_dict = create_order_instance.to_dict()
# create an instance of CreateOrder from a dict
create_order_from_dict = CreateOrder.from_dict(create_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


