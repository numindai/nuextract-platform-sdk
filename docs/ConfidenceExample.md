# ConfidenceExample


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document_id** | **str** |  | 
**result** | **object** |  | 

## Example

```python
from numind.models.confidence_example import ConfidenceExample

# TODO update the JSON string below
json = "{}"
# create an instance of ConfidenceExample from a JSON string
confidence_example_instance = ConfidenceExample.from_json(json)
# print the JSON string representation of the object
print(ConfidenceExample.to_json())

# convert the object into a dict
confidence_example_dict = confidence_example_instance.to_dict()
# create an instance of ConfidenceExample from a dict
confidence_example_from_dict = ConfidenceExample.from_dict(confidence_example_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


