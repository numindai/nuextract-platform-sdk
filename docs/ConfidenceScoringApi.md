# numind.openapi_client.ConfidenceScoringApi

All URIs are relative to *https://nuextract.ai*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_api_confidence_scoring_jobs_confidencejobid**](ConfidenceScoringApi.md#get_api_confidence_scoring_jobs_confidencejobid) | **GET** /api/confidence-scoring/jobs/{confidenceJobId} | 
[**post_api_confidence_scoring_jobs**](ConfidenceScoringApi.md#post_api_confidence_scoring_jobs) | **POST** /api/confidence-scoring/jobs | 


# **get_api_confidence_scoring_jobs_confidencejobid**
> ConfidenceResponse get_api_confidence_scoring_jobs_confidencejobid(confidence_job_id, x_organization_id=x_organization_id)

Retrieve a completed confidence job's scores, input/output/total token counts, aggregate log probability
and probability, finish reason and model. Scores mirror the extraction tree, with generated
list completeness scores. `outputProb` is the geometric mean of the recalibrated scores.
`logprobs` is the sum of the original marker log probabilities.
A pending or running job returns `400` with `JobNotCompleted`.
Failed, timed-out and canceled jobs use the common job errors.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.confidence_response import ConfidenceResponse
from numind.openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://nuextract.ai
# See configuration.py for a list of all supported configuration parameters.
configuration = numind.openapi_client.Configuration(host="https://nuextract.ai")

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with numind.openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = numind.openapi_client.ConfidenceScoringApi(api_client)
    confidence_job_id = "confidence_job_id_example"  # str |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)

    try:
        api_response = api_instance.get_api_confidence_scoring_jobs_confidencejobid(
            confidence_job_id, x_organization_id=x_organization_id
        )
        print(
            "The response of ConfidenceScoringApi->get_api_confidence_scoring_jobs_confidencejobid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling ConfidenceScoringApi->get_api_confidence_scoring_jobs_confidencejobid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **confidence_job_id** | **str**|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 

### Return type

[**ConfidenceResponse**](ConfidenceResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Job completed successfully. |  -  |
**400** | Invalid request or job not completed (JobNotCompleted). |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Confidence is disabled or access is denied. |  -  |
**404** | Job, project or document not found in the active scope. |  -  |
**409** | Confidence job canceled (JobCanceled). |  -  |
**429** | Confidence job failed with a rate-limit error. |  -  |
**500** | Confidence job failed or timed out (JobTimeout), or its stored result is unreadable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_confidence_scoring_jobs**
> JobIdResponse post_api_confidence_scoring_jobs(file, parameters, x_organization_id=x_organization_id, timeout=timeout, low_priority=low_priority, rasterization_dpi=rasterization_dpi, image_width=image_width, example_files=example_files)

Start confidence inference by uploading all inputs, without a project.
Send multipart `file`, a JSON `parameters` part, optional `rasterizationDPI` and `imageWidth`,
and optional repeated `exampleFiles` parts. The `parameters.exampleExtractions` array contains extraction objects,
one per example file in the same order. No example selection is performed.
The optional `parameters.settings.preferredModality` selects document content in the same way as extraction.
Optional `parameters.settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1).

```json
{"template":{"total":"string"},"extraction":{"total":"120 €"},"instructions":"Read the total.","exampleExtractions":[{"total":"50 €"}]}
```

```bash
curl -X POST "$BASE_URL/api/confidence-scoring/jobs" \
  -H "Authorization: Bearer $API_KEY" \
  -F 'file=@invoice.pdf' \
  -F 'parameters={"template":{"total":"string"},"extraction":{"total":"120 €"},"exampleExtractions":[{"total":"50 €"}]};type=application/json' \
  -F 'exampleFiles=@example.pdf'
```
Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read
`GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream.
`timeout` and `lowPriority` follow the other inference endpoints.
Confidence calls are free. Token counts are recorded for usage reporting.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.content_project_settings_response_image_width import (
    ContentProjectSettingsResponseImageWidth,
)
from numind.models.content_project_settings_response_rasterization_dpi import (
    ContentProjectSettingsResponseRasterizationDPI,
)
from numind.models.file_confidence_parameters import FileConfidenceParameters
from numind.models.job_id_response import JobIdResponse
from numind.openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://nuextract.ai
# See configuration.py for a list of all supported configuration parameters.
configuration = numind.openapi_client.Configuration(host="https://nuextract.ai")

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with numind.openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = numind.openapi_client.ConfidenceScoringApi(api_client)
    file = None  # bytes | Target file to convert into a document.
    parameters = (
        numind.openapi_client.FileConfidenceParameters()
    )  # FileConfidenceParameters |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)
    rasterization_dpi = (
        numind.openapi_client.ContentProjectSettingsResponseRasterizationDPI()
    )  # ContentProjectSettingsResponseRasterizationDPI |  (optional)
    image_width = (
        numind.openapi_client.ContentProjectSettingsResponseImageWidth()
    )  # ContentProjectSettingsResponseImageWidth |  (optional)
    example_files = None  # List[bytes] | Example files in the same order as parameters.exampleExtractions, one per result. (optional)

    try:
        api_response = api_instance.post_api_confidence_scoring_jobs(
            file,
            parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            example_files=example_files,
        )
        print(
            "The response of ConfidenceScoringApi->post_api_confidence_scoring_jobs:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling ConfidenceScoringApi->post_api_confidence_scoring_jobs: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **bytes**| Target file to convert into a document. | 
 **parameters** | [**FileConfidenceParameters**](FileConfidenceParameters.md)|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]
 **rasterization_dpi** | [**ContentProjectSettingsResponseRasterizationDPI**](ContentProjectSettingsResponseRasterizationDPI.md)|  | [optional] 
 **image_width** | [**ContentProjectSettingsResponseImageWidth**](ContentProjectSettingsResponseImageWidth.md)|  | [optional] 
 **example_files** | **List[bytes]**| Example files in the same order as parameters.exampleExtractions, one per result. | [optional] 

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid request or job not completed (JobNotCompleted). |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Confidence is disabled or access is denied. |  -  |
**404** | Job, project or document not found in the active scope. |  -  |
**500** | Invalid stored job data or internal error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

