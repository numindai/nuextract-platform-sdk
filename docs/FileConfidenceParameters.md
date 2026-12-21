# FileConfidenceParameters

JSON part containing template, extraction, instructions, optional modality and recalibration settings, and example results.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template** | **object** |  | 
**extraction** | **object** |  | 
**instructions** | **str** |  | 
**example_extractions** | **List[object]** |  | [optional] 
**settings** | [**ConfidenceSettings**](ConfidenceSettings.md) |  | [optional] 

## Example

```python
from numind.models.file_confidence_parameters import FileConfidenceParameters

# TODO update the JSON string below
json = "{}"
# create an instance of FileConfidenceParameters from a JSON string
file_confidence_parameters_instance = FileConfidenceParameters.from_json(json)
# print the JSON string representation of the object
print(FileConfidenceParameters.to_json())

# convert the object into a dict
file_confidence_parameters_dict = file_confidence_parameters_instance.to_dict()
# create an instance of FileConfidenceParameters from a dict
file_confidence_parameters_from_dict = FileConfidenceParameters.from_dict(
    file_confidence_parameters_dict
)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


