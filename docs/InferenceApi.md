# numind.openapi_client.InferenceApi

All URIs are relative to *https://nuextract.ai*

Method | HTTP request | Description
------------- | ------------- | -------------
[**post_api_confidence_scoring_jobs_document_documentid**](InferenceApi.md#post_api_confidence_scoring_jobs_document_documentid) | **POST** /api/confidence-scoring/jobs/document/{documentId} | 
[**post_api_confidence_scoring_jobs_from_extraction_sourcejobid**](InferenceApi.md#post_api_confidence_scoring_jobs_from_extraction_sourcejobid) | **POST** /api/confidence-scoring/jobs/from-extraction/{sourceJobId} | 
[**post_api_content_extraction_contentprojectid_jobs_document_documentid**](InferenceApi.md#post_api_content_extraction_contentprojectid_jobs_document_documentid) | **POST** /api/content-extraction/{contentProjectId}/jobs/document/{documentId} | 
[**post_api_localization_jobs_document_documentid**](InferenceApi.md#post_api_localization_jobs_document_documentid) | **POST** /api/localization/jobs/document/{documentId} | 
[**post_api_localization_jobs_from_extraction_sourcejobid**](InferenceApi.md#post_api_localization_jobs_from_extraction_sourcejobid) | **POST** /api/localization/jobs/from-extraction/{sourceJobId} | 
[**post_api_structured_extraction_structuredprojectid_jobs_document_documentid**](InferenceApi.md#post_api_structured_extraction_structuredprojectid_jobs_document_documentid) | **POST** /api/structured-extraction/{structuredProjectId}/jobs/document/{documentId} | 
[**post_api_template_generation_jobs_document_documentid**](InferenceApi.md#post_api_template_generation_jobs_document_documentid) | **POST** /api/template-generation/jobs/document/{documentId} | 


# **post_api_confidence_scoring_jobs_document_documentid**
> JobIdResponse post_api_confidence_scoring_jobs_document_documentid(document_id, confidence_parameters, x_organization_id=x_organization_id, timeout=timeout, low_priority=low_priority)

Start confidence inference from an existing document and explicit inputs.
Supply `template`, a non-empty `extraction` object, optional `instructions` (default empty),
optional `examples` containing `{ "documentId": "doc_...", "result": { "total": "120 €" } }`,
and optional `settings.preferredModality` (`"image"`, `"text"`, or `"image_and_text"`; default `"image"`).
Optional `settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1).
All documents must belong to the active scope.
Example order is preserved; no example selection is performed.
Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read
`GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream.
`timeout` and `lowPriority` follow the other inference endpoints.
Confidence calls are free. Token counts are recorded for usage reporting.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.confidence_parameters import ConfidenceParameters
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    document_id = "document_id_example"  # str |
    confidence_parameters = {
        "template": {"total": "string"},
        "extraction": {"total": "120 €"},
        "instructions": "",
        "settings": {"preferredModality": "image"},
        "type": "object",
    }  # ConfidenceParameters |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = (
            api_instance.post_api_confidence_scoring_jobs_document_documentid(
                document_id,
                confidence_parameters,
                x_organization_id=x_organization_id,
                timeout=timeout,
                low_priority=low_priority,
            )
        )
        print(
            "The response of InferenceApi->post_api_confidence_scoring_jobs_document_documentid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_confidence_scoring_jobs_document_documentid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **str**|  | 
 **confidence_parameters** | [**ConfidenceParameters**](ConfidenceParameters.md)|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: application/json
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

# **post_api_confidence_scoring_jobs_from_extraction_sourcejobid**
> JobIdResponse post_api_confidence_scoring_jobs_from_extraction_sourcejobid(source_job_id, x_organization_id=x_organization_id, timeout=timeout, low_priority=low_priority)

Start confidence inference from a completed structured extraction job, with or without a project.
Uses the recorded template, instructions, extraction, preferred modality and selected example references.
The confidence job uses the project's current `confidenceRecalibrationTemperature` at submission.
For a projectless extraction it uses the value saved with the extraction.
Project examples are read by their recorded IDs; projectless examples use their recorded input indices.
Missing examples are skipped in selected order, without replacements. Project example contents are read
as they currently exist, including their document and expected result.
We recommend keeping the project locked from before the source extraction starts through the confidence request
so that its examples remain unchanged. Locking the project after an example was edited does not restore
the example used by the source extraction. If examples have changed, use an explicit-input endpoint instead:
`POST /api/confidence-scoring/jobs/document/{documentId}` or `POST /api/confidence-scoring/jobs`, supplying the original
example documents and expected results.
Older jobs missing required template, instructions or selected example references
must use one of the explicit-input endpoints instead. Incomplete or partial extractions are rejected.
Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read
`GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream.
`timeout` and `lowPriority` follow the other inference endpoints.
Confidence calls are free. Token counts are recorded for usage reporting.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    source_job_id = "source_job_id_example"  # str |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = (
            api_instance.post_api_confidence_scoring_jobs_from_extraction_sourcejobid(
                source_job_id,
                x_organization_id=x_organization_id,
                timeout=timeout,
                low_priority=low_priority,
            )
        )
        print(
            "The response of InferenceApi->post_api_confidence_scoring_jobs_from_extraction_sourcejobid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_confidence_scoring_jobs_from_extraction_sourcejobid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source_job_id** | **str**|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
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

# **post_api_content_extraction_contentprojectid_jobs_document_documentid**
> JobIdResponse post_api_content_extraction_contentprojectid_jobs_document_documentid(content_project_id, document_id, x_organization_id=x_organization_id, timeout=timeout, low_priority=low_priority)


 Extract content from the provided document in markdown format as an async job.
 Inference parameters are resolved from the project settings first, then platform defaults when absent:
 - `topP`, `topK`: project setting -> platform default
 - `temperature`: project setting -> platform default
 - `maxOutputTokens`: project setting -> platform default
 - `enableThinking`: project setting
 - `thinkingTokenBudget`: project setting
 - `loopDetection`: project setting
 - `randomSeed`: project setting (`random` or a fixed 64-bit integer string)
 - `rasterizationDPI`: project setting -> platform default (used only when document conversion is needed upstream)

#### Response:
 Returns a JSON containing the job ID that can be used to retrieve the job status and results.

 If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.
 The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.
 If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.
 and an HTTP code 206 is returned.

#### Error Responses:
`404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.

`403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,
 or if the user's billing quota is exceeded.
   

### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    content_project_id = "content_project_id_example"  # str | Unique content extraction project identifier.
    document_id = "document_id_example"  # str | Unique document identifier.
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = api_instance.post_api_content_extraction_contentprojectid_jobs_document_documentid(
            content_project_id,
            document_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
        )
        print(
            "The response of InferenceApi->post_api_content_extraction_contentprojectid_jobs_document_documentid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_content_extraction_contentprojectid_jobs_document_documentid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **content_project_id** | **str**| Unique content extraction project identifier. | 
 **document_id** | **str**| Unique document identifier. | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid value for: query parameter lowPriority |  -  |
**0** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_localization_jobs_document_documentid**
> JobIdResponse post_api_localization_jobs_document_documentid(document_id, localization_parameters, x_organization_id=x_organization_id, timeout=timeout, low_priority=low_priority)


Start an asynchronous localization job, without a project, from an existing **Document** and a supplied extraction.
The model locates each value of the extraction in the document pages and returns `{page, bbox}` boxes.
The document must contain image pages.

#### Request JSON:
```json
{
  "extraction": {
    "invoiceNumber": "INV-001",
    "vendor": "ACME Corp",
    "total": "120 €"
  },
  "settings": {
    "temperature": 0.2,
    "topP": 0.95,
    "topK": 20,
    "maxOutputTokens": "2048",
    "loopDetection": true,
    "randomSeed": "42"
  }
}
```

#### Fields:
`extraction` is required: a non-empty JSON object, usually the result of a structured extraction on the same document.
An empty extraction is rejected with `400 Bad Request`.

`settings` is optional. Supported keys are `temperature`, `topP`, `topK`, `maxOutputTokens`, `loopDetection` and `randomSeed`.
Omitted settings use the defaults: temperature 0.2, `maxOutputTokens` `"120000"`
(`"Unlimited"` for no limit), loop detection enabled, and `randomSeed` `"2022"`.
Top P defaults to 0.95 and Top K to 20. Use `"topK": "disabled"` to disable filtering by token count.
`randomSeed` must be a string containing a 64-bit integer or `"random"`.

#### Error Responses:
`400 Bad Request` - If the extraction is empty, the request body is invalid, or the **Document** has no image pages.

`404 Not Found` - If a **Document** with the specified `documentId` does not exist.

`403 Forbidden` - If the user does not have permission to use this **Document**, or if localization is disabled for this instance.

#### Response:
Returns a JSON containing the job ID, for example `{"jobId": "..."}`.
Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`.
The billing quota is checked when the job runs, not when it is created.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
from numind.models.job_id_response import JobIdResponse
from numind.models.localization_parameters import LocalizationParameters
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    document_id = "document_id_example"  # str |
    localization_parameters = {
        "extraction": {"total": "120 €"},
        "settings": {
            "temperature": 0.2,
            "maxOutputTokens": "2048",
            "loopDetection": true,
            "randomSeed": "42",
            "topP": 0.95,
            "topK": 20,
        },
    }  # LocalizationParameters |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = api_instance.post_api_localization_jobs_document_documentid(
            document_id,
            localization_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
        )
        print(
            "The response of InferenceApi->post_api_localization_jobs_document_documentid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_localization_jobs_document_documentid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **str**|  | 
 **localization_parameters** | [**LocalizationParameters**](LocalizationParameters.md)|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid request or job not completed (JobNotCompleted). |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Localization is disabled or access is denied. |  -  |
**404** | Job, project or document not found in the active scope. |  -  |
**500** | Invalid stored job data or internal error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_localization_jobs_from_extraction_sourcejobid**
> JobIdResponse post_api_localization_jobs_from_extraction_sourcejobid(source_job_id, x_organization_id=x_organization_id, timeout=timeout, low_priority=low_priority)


Start localization inference from a completed structured extraction job, with or without a project.
The extraction is taken from the source job's result; the request has no body.
The extraction must have no partial error, and its document must contain image pages.
Uses the source job's temperature, topP, topK, maxOutputTokens, loopDetection and randomSeed settings.

#### Error Responses:
`400 Bad Request` - If the source job is not a structured extraction job, did not complete (failed, timed out or canceled),
 has a partial error, or its document has no image pages.

`404 Not Found` - If a job with the specified `sourceJobId` does not exist.

`403 Forbidden` - If the user does not have permission to access the source job, or if localization is disabled for this instance.

#### Response:
Returns a JSON containing the job ID, for example `{"jobId": "..."}`.
Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`.
The billing quota is checked when the job runs, not when it is created.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    source_job_id = "source_job_id_example"  # str |
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = (
            api_instance.post_api_localization_jobs_from_extraction_sourcejobid(
                source_job_id,
                x_organization_id=x_organization_id,
                timeout=timeout,
                low_priority=low_priority,
            )
        )
        print(
            "The response of InferenceApi->post_api_localization_jobs_from_extraction_sourcejobid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_localization_jobs_from_extraction_sourcejobid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **source_job_id** | **str**|  | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid request or job not completed (JobNotCompleted). |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Localization is disabled or access is denied. |  -  |
**404** | Job, project or document not found in the active scope. |  -  |
**500** | Invalid stored job data or internal error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_structured_extraction_structuredprojectid_jobs_document_documentid**
> JobIdResponse post_api_structured_extraction_structuredprojectid_jobs_document_documentid(structured_project_id, document_id, x_organization_id=x_organization_id, temperature=temperature, top_p=top_p, top_k=top_k, image_width=image_width, preferred_modality=preferred_modality, max_output_tokens=max_output_tokens, max_example_token_number=max_example_token_number, max_example_number=max_example_number, min_example_similarity=min_example_similarity, enable_thinking=enable_thinking, thinking_token_budget=thinking_token_budget, loop_detection=loop_detection, random_seed=random_seed, timeout=timeout, low_priority=low_priority)


 Performs structured information extraction inference on the provided document as an async job.
 The document must be compatible with the template of the project.
 Inference **temperature** can be set in the project settings.

#### Response:
 Returns a JSON containing the job ID that can be used to retrieve the job status and results.

 If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.
 The ***result*** field is guaranteed to conform to the template.
 If the model returns an invalid response, the ***result*** contains an empty template.
 In this case, the raw response is additionally included in ***rawResponse*** field,
 together with the error message.
 If the model does not finish normally, the job result is returned with HTTP code 206,
 even when post-processing recovers usable structured information. Reaching the output token limit is reported as truncation.

#### Error Responses:
`404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.

`403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,
 or if the user's billing quota is exceeded.
   
#### Settings:
Request settings override the project settings. Omitted settings use the project's values.
New and reset projects use temperature 0.2, Top P 0.95 and Top K 20.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    structured_project_id = "structured_project_id_example"  # str | Unique structured extraction project identifier.
    document_id = "document_id_example"  # str | Unique document identifier.
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    temperature = 3.4  # float | Model temperature. Controls output diversity. Ranges between 0 and 2. (optional)
    top_p = 3.4  # float | Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive. (optional)
    top_k = "top_k_example"  # str | Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit. (optional)
    image_width = "image_width_example"  # str | Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. (optional)
    preferred_modality = "preferred_modality_example"  # str | Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. (optional)
    max_output_tokens = "max_output_tokens_example"  # str | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. (optional)
    max_example_token_number = 56  # int | Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window. (optional)
    max_example_number = "max_example_number_example"  # str | Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit. (optional)
    min_example_similarity = 3.4  # float | Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match. (optional)
    enable_thinking = True  # bool | Enable thinking/reasoning. (optional)
    thinking_token_budget = "thinking_token_budget_example"  # str | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. (optional)
    loop_detection = (
        True  # bool | Stop the generation when the model repeats itself. (optional)
    )
    random_seed = "random_seed_example"  # str | Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = api_instance.post_api_structured_extraction_structuredprojectid_jobs_document_documentid(
            structured_project_id,
            document_id,
            x_organization_id=x_organization_id,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            image_width=image_width,
            preferred_modality=preferred_modality,
            max_output_tokens=max_output_tokens,
            max_example_token_number=max_example_token_number,
            max_example_number=max_example_number,
            min_example_similarity=min_example_similarity,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            random_seed=random_seed,
            timeout=timeout,
            low_priority=low_priority,
        )
        print(
            "The response of InferenceApi->post_api_structured_extraction_structuredprojectid_jobs_document_documentid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_structured_extraction_structuredprojectid_jobs_document_documentid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **structured_project_id** | **str**| Unique structured extraction project identifier. | 
 **document_id** | **str**| Unique document identifier. | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **temperature** | **float**| Model temperature. Controls output diversity. Ranges between 0 and 2. | [optional] 
 **top_p** | **float**| Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive. | [optional] 
 **top_k** | **str**| Maximum number of candidate tokens, from 10 to 500 inclusive. Use &#39;disabled&#39; to remove the limit. | [optional] 
 **image_width** | **str**| Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. | [optional] 
 **preferred_modality** | **str**| Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. | [optional] 
 **max_output_tokens** | **str**| Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | [optional] 
 **max_example_token_number** | **int**| Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model&#39;s context window. | [optional] 
 **max_example_number** | **str**| Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit. | [optional] 
 **min_example_similarity** | **float**| Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match. | [optional] 
 **enable_thinking** | **bool**| Enable thinking/reasoning. | [optional] 
 **thinking_token_budget** | **str**| Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | [optional] 
 **loop_detection** | **bool**| Stop the generation when the model repeats itself. | [optional] 
 **random_seed** | **str**| Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or &#x60;random&#x60; to generate one for each inference. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid value for: query parameter temperature, Invalid value for: query parameter topP, Invalid value for: query parameter maxExampleTokenNumber, Invalid value for: query parameter minExampleSimilarity, Invalid value for: query parameter enableThinking, Invalid value for: query parameter loopDetection, Invalid value for: query parameter lowPriority |  -  |
**0** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_api_template_generation_jobs_document_documentid**
> JobIdResponse post_api_template_generation_jobs_document_documentid(document_id, x_organization_id=x_organization_id, enable_thinking=enable_thinking, thinking_token_budget=thinking_token_budget, loop_detection=loop_detection, image_width=image_width, preferred_modality=preferred_modality, timeout=timeout, low_priority=low_priority)


 Derive a template from the provided **Document** as an async job.
 Potentially, this endpoint can equally be used to correct the template to conform to the NuExtract standard.
 The resulting template is a JSON object that can be used as a project template.

#### Response:
 Returns a JSON containing the job ID that can be used to retrieve the job status and results.

 If the job is completed successfully, the job's output data will contain the derived template.
 The response is an empty template if the derivation fails.

#### Error Responses:
`404 Not Found` - If a **Document** with the specified `documentId` does not exist.

`403 Forbidden` - If the user does not have permission to run inference on this **Document** or if the user's billing quota is exceeded.
   
#### Settings:
Omitted settings use template-generation defaults: thinking disabled, thinking token budget 15000,
and loop detection enabled.


### Example

* OAuth Authentication (oauth2Auth):

```python
import numind.openapi_client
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
    api_instance = numind.openapi_client.InferenceApi(api_client)
    document_id = "document_id_example"  # str | Unique document identifier.
    x_organization_id = "x_organization_id_example"  # str | Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. (optional)
    enable_thinking = True  # bool | Enable thinking/reasoning. (optional)
    thinking_token_budget = "thinking_token_budget_example"  # str | Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. (optional)
    loop_detection = (
        True  # bool | Stop the generation when the model repeats itself. (optional)
    )
    image_width = "image_width_example"  # str | Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. (optional)
    preferred_modality = "preferred_modality_example"  # str | Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. (optional)
    timeout = "timeout_example"  # str | Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h (optional)
    low_priority = False  # bool | Submit this job with lower scheduling priority in the job queue and inference engine. (optional) (default to False)

    try:
        api_response = (
            api_instance.post_api_template_generation_jobs_document_documentid(
                document_id,
                x_organization_id=x_organization_id,
                enable_thinking=enable_thinking,
                thinking_token_budget=thinking_token_budget,
                loop_detection=loop_detection,
                image_width=image_width,
                preferred_modality=preferred_modality,
                timeout=timeout,
                low_priority=low_priority,
            )
        )
        print(
            "The response of InferenceApi->post_api_template_generation_jobs_document_documentid:\n"
        )
        pprint(api_response)
    except Exception as e:
        print(
            "Exception when calling InferenceApi->post_api_template_generation_jobs_document_documentid: %s\n"
            % e
        )
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **str**| Unique document identifier. | 
 **x_organization_id** | **str**| Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key. | [optional] 
 **enable_thinking** | **bool**| Enable thinking/reasoning. | [optional] 
 **thinking_token_budget** | **str**| Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled. | [optional] 
 **loop_detection** | **bool**| Stop the generation when the model repeats itself. | [optional] 
 **image_width** | **str**| Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed. | [optional] 
 **preferred_modality** | **str**| Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent. | [optional] 
 **timeout** | **str**| Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h | [optional] 
 **low_priority** | **bool**| Submit this job with lower scheduling priority in the job queue and inference engine. | [optional] [default to False]

### Return type

[**JobIdResponse**](JobIdResponse.md)

### Authorization

[oauth2Auth](../README.md#oauth2Auth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/plain

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** | Invalid value for: query parameter enableThinking, Invalid value for: query parameter loopDetection, Invalid value for: query parameter lowPriority |  -  |
**0** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

