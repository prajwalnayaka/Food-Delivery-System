# ListOrder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**all_orders** | [**List[Order]**](Order.md) |  | 

## Example

```python
from food_sdk.models.list_order import ListOrder

# TODO update the JSON string below
json = "{}"
# create an instance of ListOrder from a JSON string
list_order_instance = ListOrder.from_json(json)
# print the JSON string representation of the object
print(ListOrder.to_json())

# convert the object into a dict
list_order_dict = list_order_instance.to_dict()
# create an instance of ListOrder from a dict
list_order_from_dict = ListOrder.from_dict(list_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


