# ListRestaurant


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available_restaurants** | [**List[Restaurant]**](Restaurant.md) |  | 

## Example

```python
from food_sdk.models.list_restaurant import ListRestaurant

# TODO update the JSON string below
json = "{}"
# create an instance of ListRestaurant from a JSON string
list_restaurant_instance = ListRestaurant.from_json(json)
# print the JSON string representation of the object
print(ListRestaurant.to_json())

# convert the object into a dict
list_restaurant_dict = list_restaurant_instance.to_dict()
# create an instance of ListRestaurant from a dict
list_restaurant_from_dict = ListRestaurant.from_dict(list_restaurant_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


