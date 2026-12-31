# CreateRestaurant

Sent by the user

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**restaurant_name** | **str** |  | 
**is_open** | **bool** |  | 

## Example

```python
from food_sdk.models.create_restaurant import CreateRestaurant

# TODO update the JSON string below
json = "{}"
# create an instance of CreateRestaurant from a JSON string
create_restaurant_instance = CreateRestaurant.from_json(json)
# print the JSON string representation of the object
print(CreateRestaurant.to_json())

# convert the object into a dict
create_restaurant_dict = create_restaurant_instance.to_dict()
# create an instance of CreateRestaurant from a dict
create_restaurant_from_dict = CreateRestaurant.from_dict(create_restaurant_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


