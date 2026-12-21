"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

from typing import Annotated, Any, Dict, List, Optional, Tuple, Union

from pydantic import Field, StrictBool, StrictFloat, StrictInt, StrictStr, validate_call

from numind.api_response import ApiResponse
from numind.models.confidence_parameters import ConfidenceParameters
from numind.models.job_id_response import JobIdResponse
from numind.models.localization_parameters import LocalizationParameters
from numind.openapi_client_async.api_client import ApiClient, RequestSerialized
from numind.openapi_client_async.rest import RESTResponseType


class InferenceApi:
    """
    NOTE: This class is auto generated by OpenAPI Generator
    Ref: https://openapi-generator.tech

    Do not edit the class manually.
    """

    def __init__(self, api_client=None) -> None:
        if api_client is None:
            api_client = ApiClient.get_default()
        self.api_client = api_client

    @validate_call
    async def post_api_confidence_scoring_jobs_document_documentid(
        self,
        document_id: StrictStr,
        confidence_parameters: ConfidenceParameters,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_confidence_scoring_jobs_document_documentid

        Start confidence inference from an existing document and explicit inputs. Supply `template`, a non-empty `extraction` object, optional `instructions` (default empty), optional `examples` containing `{ \"documentId\": \"doc_...\", \"result\": { \"total\": \"120 €\" } }`, and optional `settings.preferredModality` (`\"image\"`, `\"text\"`, or `\"image_and_text\"`; default `\"image\"`). Optional `settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1). All documents must belong to the active scope. Example order is preserved; no example selection is performed. Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param document_id: (required)
        :type document_id: str
        :param confidence_parameters: (required)
        :type confidence_parameters: ConfidenceParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_confidence_scoring_jobs_document_documentid_serialize(
            document_id=document_id,
            confidence_parameters=confidence_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_confidence_scoring_jobs_document_documentid_with_http_info(
        self,
        document_id: StrictStr,
        confidence_parameters: ConfidenceParameters,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_confidence_scoring_jobs_document_documentid

        Start confidence inference from an existing document and explicit inputs. Supply `template`, a non-empty `extraction` object, optional `instructions` (default empty), optional `examples` containing `{ \"documentId\": \"doc_...\", \"result\": { \"total\": \"120 €\" } }`, and optional `settings.preferredModality` (`\"image\"`, `\"text\"`, or `\"image_and_text\"`; default `\"image\"`). Optional `settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1). All documents must belong to the active scope. Example order is preserved; no example selection is performed. Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param document_id: (required)
        :type document_id: str
        :param confidence_parameters: (required)
        :type confidence_parameters: ConfidenceParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_confidence_scoring_jobs_document_documentid_serialize(
            document_id=document_id,
            confidence_parameters=confidence_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_confidence_scoring_jobs_document_documentid_without_preload_content(
        self,
        document_id: StrictStr,
        confidence_parameters: ConfidenceParameters,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_confidence_scoring_jobs_document_documentid

        Start confidence inference from an existing document and explicit inputs. Supply `template`, a non-empty `extraction` object, optional `instructions` (default empty), optional `examples` containing `{ \"documentId\": \"doc_...\", \"result\": { \"total\": \"120 €\" } }`, and optional `settings.preferredModality` (`\"image\"`, `\"text\"`, or `\"image_and_text\"`; default `\"image\"`). Optional `settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1). All documents must belong to the active scope. Example order is preserved; no example selection is performed. Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param document_id: (required)
        :type document_id: str
        :param confidence_parameters: (required)
        :type confidence_parameters: ConfidenceParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_confidence_scoring_jobs_document_documentid_serialize(
            document_id=document_id,
            confidence_parameters=confidence_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_confidence_scoring_jobs_document_documentid_serialize(
        self,
        document_id,
        confidence_parameters,
        x_organization_id,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if document_id is not None:
            _path_params["documentId"] = document_id
        # process the query parameters
        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter
        if confidence_parameters is not None:
            _body_params = confidence_parameters

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json"]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, "Content-Type", _content_type)
        else:
            _default_content_type = self.api_client.select_header_content_type(
                ["application/json"]
            )
            if _default_content_type is not None:
                self.api_client._set_header(
                    _header_params, "Content-Type", _default_content_type
                )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/confidence-scoring/jobs/document/{documentId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_confidence_scoring_jobs_from_extraction_sourcejobid(
        self,
        source_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_confidence_scoring_jobs_from_extraction_sourcejobid

        Start confidence inference from a completed structured extraction job, with or without a project. Uses the recorded template, instructions, extraction, preferred modality and selected example references. The confidence job uses the project's current `confidenceRecalibrationTemperature` at submission. For a projectless extraction it uses the value saved with the extraction. Project examples are read by their recorded IDs; projectless examples use their recorded input indices. Missing examples are skipped in selected order, without replacements. Project example contents are read as they currently exist, including their document and expected result. We recommend keeping the project locked from before the source extraction starts through the confidence request so that its examples remain unchanged. Locking the project after an example was edited does not restore the example used by the source extraction. If examples have changed, use an explicit-input endpoint instead: `POST /api/confidence-scoring/jobs/document/{documentId}` or `POST /api/confidence-scoring/jobs`, supplying the original example documents and expected results. Older jobs missing required template, instructions or selected example references must use one of the explicit-input endpoints instead. Incomplete or partial extractions are rejected. Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param source_job_id: (required)
        :type source_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_confidence_scoring_jobs_from_extraction_sourcejobid_serialize(
            source_job_id=source_job_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_confidence_scoring_jobs_from_extraction_sourcejobid_with_http_info(
        self,
        source_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_confidence_scoring_jobs_from_extraction_sourcejobid

        Start confidence inference from a completed structured extraction job, with or without a project. Uses the recorded template, instructions, extraction, preferred modality and selected example references. The confidence job uses the project's current `confidenceRecalibrationTemperature` at submission. For a projectless extraction it uses the value saved with the extraction. Project examples are read by their recorded IDs; projectless examples use their recorded input indices. Missing examples are skipped in selected order, without replacements. Project example contents are read as they currently exist, including their document and expected result. We recommend keeping the project locked from before the source extraction starts through the confidence request so that its examples remain unchanged. Locking the project after an example was edited does not restore the example used by the source extraction. If examples have changed, use an explicit-input endpoint instead: `POST /api/confidence-scoring/jobs/document/{documentId}` or `POST /api/confidence-scoring/jobs`, supplying the original example documents and expected results. Older jobs missing required template, instructions or selected example references must use one of the explicit-input endpoints instead. Incomplete or partial extractions are rejected. Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param source_job_id: (required)
        :type source_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_confidence_scoring_jobs_from_extraction_sourcejobid_serialize(
            source_job_id=source_job_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_confidence_scoring_jobs_from_extraction_sourcejobid_without_preload_content(
        self,
        source_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_confidence_scoring_jobs_from_extraction_sourcejobid

        Start confidence inference from a completed structured extraction job, with or without a project. Uses the recorded template, instructions, extraction, preferred modality and selected example references. The confidence job uses the project's current `confidenceRecalibrationTemperature` at submission. For a projectless extraction it uses the value saved with the extraction. Project examples are read by their recorded IDs; projectless examples use their recorded input indices. Missing examples are skipped in selected order, without replacements. Project example contents are read as they currently exist, including their document and expected result. We recommend keeping the project locked from before the source extraction starts through the confidence request so that its examples remain unchanged. Locking the project after an example was edited does not restore the example used by the source extraction. If examples have changed, use an explicit-input endpoint instead: `POST /api/confidence-scoring/jobs/document/{documentId}` or `POST /api/confidence-scoring/jobs`, supplying the original example documents and expected results. Older jobs missing required template, instructions or selected example references must use one of the explicit-input endpoints instead. Incomplete or partial extractions are rejected. Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param source_job_id: (required)
        :type source_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_confidence_scoring_jobs_from_extraction_sourcejobid_serialize(
            source_job_id=source_job_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_confidence_scoring_jobs_from_extraction_sourcejobid_serialize(
        self,
        source_job_id,
        x_organization_id,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if source_job_id is not None:
            _path_params["sourceJobId"] = source_job_id
        # process the query parameters
        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json"]
            )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/confidence-scoring/jobs/from-extraction/{sourceJobId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_content_extraction_contentprojectid_jobs_document_documentid(
        self,
        content_project_id: Annotated[
            StrictStr,
            Field(description="Unique content extraction project identifier."),
        ],
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_content_extraction_contentprojectid_jobs_document_documentid

          Extract content from the provided document in markdown format as an async job.  Inference parameters are resolved from the project settings first, then platform defaults when absent:  - `topP`, `topK`: project setting -> platform default  - `temperature`: project setting -> platform default  - `maxOutputTokens`: project setting -> platform default  - `enableThinking`: project setting  - `thinkingTokenBudget`: project setting  - `loopDetection`: project setting  - `randomSeed`: project setting (`random` or a fixed 64-bit integer string)  - `rasterizationDPI`: project setting -> platform default (used only when document conversion is needed upstream)  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.  The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.  If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.  and an HTTP code 206 is returned.  #### Error Responses: `404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,  or if the user's billing quota is exceeded.

        :param content_project_id: Unique content extraction project identifier. (required)
        :type content_project_id: str
        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_content_extraction_contentprojectid_jobs_document_documentid_serialize(
            content_project_id=content_project_id,
            document_id=document_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_content_extraction_contentprojectid_jobs_document_documentid_with_http_info(
        self,
        content_project_id: Annotated[
            StrictStr,
            Field(description="Unique content extraction project identifier."),
        ],
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_content_extraction_contentprojectid_jobs_document_documentid

          Extract content from the provided document in markdown format as an async job.  Inference parameters are resolved from the project settings first, then platform defaults when absent:  - `topP`, `topK`: project setting -> platform default  - `temperature`: project setting -> platform default  - `maxOutputTokens`: project setting -> platform default  - `enableThinking`: project setting  - `thinkingTokenBudget`: project setting  - `loopDetection`: project setting  - `randomSeed`: project setting (`random` or a fixed 64-bit integer string)  - `rasterizationDPI`: project setting -> platform default (used only when document conversion is needed upstream)  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.  The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.  If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.  and an HTTP code 206 is returned.  #### Error Responses: `404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,  or if the user's billing quota is exceeded.

        :param content_project_id: Unique content extraction project identifier. (required)
        :type content_project_id: str
        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_content_extraction_contentprojectid_jobs_document_documentid_serialize(
            content_project_id=content_project_id,
            document_id=document_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_content_extraction_contentprojectid_jobs_document_documentid_without_preload_content(
        self,
        content_project_id: Annotated[
            StrictStr,
            Field(description="Unique content extraction project identifier."),
        ],
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_content_extraction_contentprojectid_jobs_document_documentid

          Extract content from the provided document in markdown format as an async job.  Inference parameters are resolved from the project settings first, then platform defaults when absent:  - `topP`, `topK`: project setting -> platform default  - `temperature`: project setting -> platform default  - `maxOutputTokens`: project setting -> platform default  - `enableThinking`: project setting  - `thinkingTokenBudget`: project setting  - `loopDetection`: project setting  - `randomSeed`: project setting (`random` or a fixed 64-bit integer string)  - `rasterizationDPI`: project setting -> platform default (used only when document conversion is needed upstream)  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.  The ***result*** field contains the extracted markdown. The ***thinking*** field contains the reasoning trace.  If one of the fields ***result*** or ***thinking*** is empty, the ***rawResponse*** field contains the raw model output.  and an HTTP code 206 is returned.  #### Error Responses: `404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,  or if the user's billing quota is exceeded.

        :param content_project_id: Unique content extraction project identifier. (required)
        :type content_project_id: str
        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_content_extraction_contentprojectid_jobs_document_documentid_serialize(
            content_project_id=content_project_id,
            document_id=document_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_content_extraction_contentprojectid_jobs_document_documentid_serialize(
        self,
        content_project_id,
        document_id,
        x_organization_id,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if content_project_id is not None:
            _path_params["contentProjectId"] = content_project_id
        if document_id is not None:
            _path_params["documentId"] = document_id
        # process the query parameters
        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json", "text/plain"]
            )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/content-extraction/{contentProjectId}/jobs/document/{documentId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_localization_jobs_document_documentid(
        self,
        document_id: StrictStr,
        localization_parameters: LocalizationParameters,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_localization_jobs_document_documentid

         Start an asynchronous localization job, without a project, from an existing **Document** and a supplied extraction. The model locates each value of the extraction in the document pages and returns `{page, bbox}` boxes. The document must contain image pages.  #### Request JSON: ```json {   \"extraction\": {     \"invoiceNumber\": \"INV-001\",     \"vendor\": \"ACME Corp\",     \"total\": \"120 €\"   },   \"settings\": {     \"temperature\": 0.2,     \"topP\": 0.95,     \"topK\": 20,     \"maxOutputTokens\": \"2048\",     \"loopDetection\": true,     \"randomSeed\": \"42\"   } } ```  #### Fields: `extraction` is required: a non-empty JSON object, usually the result of a structured extraction on the same document. An empty extraction is rejected with `400 Bad Request`.  `settings` is optional. Supported keys are `temperature`, `topP`, `topK`, `maxOutputTokens`, `loopDetection` and `randomSeed`. Omitted settings use the defaults: temperature 0.2, `maxOutputTokens` `\"120000\"` (`\"Unlimited\"` for no limit), loop detection enabled, and `randomSeed` `\"2022\"`. Top P defaults to 0.95 and Top K to 20. Use `\"topK\": \"disabled\"` to disable filtering by token count. `randomSeed` must be a string containing a 64-bit integer or `\"random\"`.  #### Error Responses: `400 Bad Request` - If the extraction is empty, the request body is invalid, or the **Document** has no image pages.  `404 Not Found` - If a **Document** with the specified `documentId` does not exist.  `403 Forbidden` - If the user does not have permission to use this **Document**, or if localization is disabled for this instance.  #### Response: Returns a JSON containing the job ID, for example `{\"jobId\": \"...\"}`. Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`. The billing quota is checked when the job runs, not when it is created.

        :param document_id: (required)
        :type document_id: str
        :param localization_parameters: (required)
        :type localization_parameters: LocalizationParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_localization_jobs_document_documentid_serialize(
            document_id=document_id,
            localization_parameters=localization_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_localization_jobs_document_documentid_with_http_info(
        self,
        document_id: StrictStr,
        localization_parameters: LocalizationParameters,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_localization_jobs_document_documentid

         Start an asynchronous localization job, without a project, from an existing **Document** and a supplied extraction. The model locates each value of the extraction in the document pages and returns `{page, bbox}` boxes. The document must contain image pages.  #### Request JSON: ```json {   \"extraction\": {     \"invoiceNumber\": \"INV-001\",     \"vendor\": \"ACME Corp\",     \"total\": \"120 €\"   },   \"settings\": {     \"temperature\": 0.2,     \"topP\": 0.95,     \"topK\": 20,     \"maxOutputTokens\": \"2048\",     \"loopDetection\": true,     \"randomSeed\": \"42\"   } } ```  #### Fields: `extraction` is required: a non-empty JSON object, usually the result of a structured extraction on the same document. An empty extraction is rejected with `400 Bad Request`.  `settings` is optional. Supported keys are `temperature`, `topP`, `topK`, `maxOutputTokens`, `loopDetection` and `randomSeed`. Omitted settings use the defaults: temperature 0.2, `maxOutputTokens` `\"120000\"` (`\"Unlimited\"` for no limit), loop detection enabled, and `randomSeed` `\"2022\"`. Top P defaults to 0.95 and Top K to 20. Use `\"topK\": \"disabled\"` to disable filtering by token count. `randomSeed` must be a string containing a 64-bit integer or `\"random\"`.  #### Error Responses: `400 Bad Request` - If the extraction is empty, the request body is invalid, or the **Document** has no image pages.  `404 Not Found` - If a **Document** with the specified `documentId` does not exist.  `403 Forbidden` - If the user does not have permission to use this **Document**, or if localization is disabled for this instance.  #### Response: Returns a JSON containing the job ID, for example `{\"jobId\": \"...\"}`. Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`. The billing quota is checked when the job runs, not when it is created.

        :param document_id: (required)
        :type document_id: str
        :param localization_parameters: (required)
        :type localization_parameters: LocalizationParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_localization_jobs_document_documentid_serialize(
            document_id=document_id,
            localization_parameters=localization_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_localization_jobs_document_documentid_without_preload_content(
        self,
        document_id: StrictStr,
        localization_parameters: LocalizationParameters,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_localization_jobs_document_documentid

         Start an asynchronous localization job, without a project, from an existing **Document** and a supplied extraction. The model locates each value of the extraction in the document pages and returns `{page, bbox}` boxes. The document must contain image pages.  #### Request JSON: ```json {   \"extraction\": {     \"invoiceNumber\": \"INV-001\",     \"vendor\": \"ACME Corp\",     \"total\": \"120 €\"   },   \"settings\": {     \"temperature\": 0.2,     \"topP\": 0.95,     \"topK\": 20,     \"maxOutputTokens\": \"2048\",     \"loopDetection\": true,     \"randomSeed\": \"42\"   } } ```  #### Fields: `extraction` is required: a non-empty JSON object, usually the result of a structured extraction on the same document. An empty extraction is rejected with `400 Bad Request`.  `settings` is optional. Supported keys are `temperature`, `topP`, `topK`, `maxOutputTokens`, `loopDetection` and `randomSeed`. Omitted settings use the defaults: temperature 0.2, `maxOutputTokens` `\"120000\"` (`\"Unlimited\"` for no limit), loop detection enabled, and `randomSeed` `\"2022\"`. Top P defaults to 0.95 and Top K to 20. Use `\"topK\": \"disabled\"` to disable filtering by token count. `randomSeed` must be a string containing a 64-bit integer or `\"random\"`.  #### Error Responses: `400 Bad Request` - If the extraction is empty, the request body is invalid, or the **Document** has no image pages.  `404 Not Found` - If a **Document** with the specified `documentId` does not exist.  `403 Forbidden` - If the user does not have permission to use this **Document**, or if localization is disabled for this instance.  #### Response: Returns a JSON containing the job ID, for example `{\"jobId\": \"...\"}`. Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`. The billing quota is checked when the job runs, not when it is created.

        :param document_id: (required)
        :type document_id: str
        :param localization_parameters: (required)
        :type localization_parameters: LocalizationParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_localization_jobs_document_documentid_serialize(
            document_id=document_id,
            localization_parameters=localization_parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_localization_jobs_document_documentid_serialize(
        self,
        document_id,
        localization_parameters,
        x_organization_id,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if document_id is not None:
            _path_params["documentId"] = document_id
        # process the query parameters
        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter
        if localization_parameters is not None:
            _body_params = localization_parameters

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json"]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, "Content-Type", _content_type)
        else:
            _default_content_type = self.api_client.select_header_content_type(
                ["application/json"]
            )
            if _default_content_type is not None:
                self.api_client._set_header(
                    _header_params, "Content-Type", _default_content_type
                )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/localization/jobs/document/{documentId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_localization_jobs_from_extraction_sourcejobid(
        self,
        source_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_localization_jobs_from_extraction_sourcejobid

         Start localization inference from a completed structured extraction job, with or without a project. The extraction is taken from the source job's result; the request has no body. The extraction must have no partial error, and its document must contain image pages. Uses the source job's temperature, topP, topK, maxOutputTokens, loopDetection and randomSeed settings.  #### Error Responses: `400 Bad Request` - If the source job is not a structured extraction job, did not complete (failed, timed out or canceled),  has a partial error, or its document has no image pages.  `404 Not Found` - If a job with the specified `sourceJobId` does not exist.  `403 Forbidden` - If the user does not have permission to access the source job, or if localization is disabled for this instance.  #### Response: Returns a JSON containing the job ID, for example `{\"jobId\": \"...\"}`. Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`. The billing quota is checked when the job runs, not when it is created.

        :param source_job_id: (required)
        :type source_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_localization_jobs_from_extraction_sourcejobid_serialize(
            source_job_id=source_job_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_localization_jobs_from_extraction_sourcejobid_with_http_info(
        self,
        source_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_localization_jobs_from_extraction_sourcejobid

         Start localization inference from a completed structured extraction job, with or without a project. The extraction is taken from the source job's result; the request has no body. The extraction must have no partial error, and its document must contain image pages. Uses the source job's temperature, topP, topK, maxOutputTokens, loopDetection and randomSeed settings.  #### Error Responses: `400 Bad Request` - If the source job is not a structured extraction job, did not complete (failed, timed out or canceled),  has a partial error, or its document has no image pages.  `404 Not Found` - If a job with the specified `sourceJobId` does not exist.  `403 Forbidden` - If the user does not have permission to access the source job, or if localization is disabled for this instance.  #### Response: Returns a JSON containing the job ID, for example `{\"jobId\": \"...\"}`. Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`. The billing quota is checked when the job runs, not when it is created.

        :param source_job_id: (required)
        :type source_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_localization_jobs_from_extraction_sourcejobid_serialize(
            source_job_id=source_job_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_localization_jobs_from_extraction_sourcejobid_without_preload_content(
        self,
        source_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_localization_jobs_from_extraction_sourcejobid

         Start localization inference from a completed structured extraction job, with or without a project. The extraction is taken from the source job's result; the request has no body. The extraction must have no partial error, and its document must contain image pages. Uses the source job's temperature, topP, topK, maxOutputTokens, loopDetection and randomSeed settings.  #### Error Responses: `400 Bad Request` - If the source job is not a structured extraction job, did not complete (failed, timed out or canceled),  has a partial error, or its document has no image pages.  `404 Not Found` - If a job with the specified `sourceJobId` does not exist.  `403 Forbidden` - If the user does not have permission to access the source job, or if localization is disabled for this instance.  #### Response: Returns a JSON containing the job ID, for example `{\"jobId\": \"...\"}`. Poll GET `/api/jobs/{jobId}/status`, then retrieve the completed result with GET `/api/localization/jobs/{jobId}`. The billing quota is checked when the job runs, not when it is created.

        :param source_job_id: (required)
        :type source_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_localization_jobs_from_extraction_sourcejobid_serialize(
            source_job_id=source_job_id,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_localization_jobs_from_extraction_sourcejobid_serialize(
        self,
        source_job_id,
        x_organization_id,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if source_job_id is not None:
            _path_params["sourceJobId"] = source_job_id
        # process the query parameters
        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json"]
            )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/localization/jobs/from-extraction/{sourceJobId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_structured_extraction_structuredprojectid_jobs_document_documentid(
        self,
        structured_project_id: Annotated[
            StrictStr,
            Field(description="Unique structured extraction project identifier."),
        ],
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        temperature: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=2, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Model temperature. Controls output diversity. Ranges between 0 and 2."
            ),
        ] = None,
        top_p: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
                    Annotated[int, Field(le=1, strict=True, ge=1)],
                ]
            ],
            Field(
                description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive."
            ),
        ] = None,
        top_k: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit."
            ),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        max_output_tokens: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        max_example_token_number: Annotated[
            Optional[Annotated[int, Field(le=130000, strict=True, ge=0)]],
            Field(
                description="Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window."
            ),
        ] = None,
        max_example_number: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit."
            ),
        ] = None,
        min_example_similarity: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=1, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        random_seed: Annotated[
            Optional[StrictStr],
            Field(
                description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_structured_extraction_structuredprojectid_jobs_document_documentid

          Performs structured information extraction inference on the provided document as an async job.  The document must be compatible with the template of the project.  Inference **temperature** can be set in the project settings.  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.  The ***result*** field is guaranteed to conform to the template.  If the model returns an invalid response, the ***result*** contains an empty template.  In this case, the raw response is additionally included in ***rawResponse*** field,  together with the error message.  If the model does not finish normally, the job result is returned with HTTP code 206,  even when post-processing recovers usable structured information. Reaching the output token limit is reported as truncation.  #### Error Responses: `404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,  or if the user's billing quota is exceeded.     #### Settings: Request settings override the project settings. Omitted settings use the project's values. New and reset projects use temperature 0.2, Top P 0.95 and Top K 20.

        :param structured_project_id: Unique structured extraction project identifier. (required)
        :type structured_project_id: str
        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param temperature: Model temperature. Controls output diversity. Ranges between 0 and 2.
        :type temperature: float
        :param top_p: Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.
        :type top_p: float
        :param top_k: Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.
        :type top_k: str
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param max_output_tokens: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type max_output_tokens: str
        :param max_example_token_number: Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window.
        :type max_example_token_number: int
        :param max_example_number: Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit.
        :type max_example_number: str
        :param min_example_similarity: Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match.
        :type min_example_similarity: float
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param random_seed: Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.
        :type random_seed: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_structured_extraction_structuredprojectid_jobs_document_documentid_serialize(
            structured_project_id=structured_project_id,
            document_id=document_id,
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
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_structured_extraction_structuredprojectid_jobs_document_documentid_with_http_info(
        self,
        structured_project_id: Annotated[
            StrictStr,
            Field(description="Unique structured extraction project identifier."),
        ],
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        temperature: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=2, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Model temperature. Controls output diversity. Ranges between 0 and 2."
            ),
        ] = None,
        top_p: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
                    Annotated[int, Field(le=1, strict=True, ge=1)],
                ]
            ],
            Field(
                description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive."
            ),
        ] = None,
        top_k: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit."
            ),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        max_output_tokens: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        max_example_token_number: Annotated[
            Optional[Annotated[int, Field(le=130000, strict=True, ge=0)]],
            Field(
                description="Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window."
            ),
        ] = None,
        max_example_number: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit."
            ),
        ] = None,
        min_example_similarity: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=1, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        random_seed: Annotated[
            Optional[StrictStr],
            Field(
                description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_structured_extraction_structuredprojectid_jobs_document_documentid

          Performs structured information extraction inference on the provided document as an async job.  The document must be compatible with the template of the project.  Inference **temperature** can be set in the project settings.  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.  The ***result*** field is guaranteed to conform to the template.  If the model returns an invalid response, the ***result*** contains an empty template.  In this case, the raw response is additionally included in ***rawResponse*** field,  together with the error message.  If the model does not finish normally, the job result is returned with HTTP code 206,  even when post-processing recovers usable structured information. Reaching the output token limit is reported as truncation.  #### Error Responses: `404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,  or if the user's billing quota is exceeded.     #### Settings: Request settings override the project settings. Omitted settings use the project's values. New and reset projects use temperature 0.2, Top P 0.95 and Top K 20.

        :param structured_project_id: Unique structured extraction project identifier. (required)
        :type structured_project_id: str
        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param temperature: Model temperature. Controls output diversity. Ranges between 0 and 2.
        :type temperature: float
        :param top_p: Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.
        :type top_p: float
        :param top_k: Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.
        :type top_k: str
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param max_output_tokens: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type max_output_tokens: str
        :param max_example_token_number: Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window.
        :type max_example_token_number: int
        :param max_example_number: Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit.
        :type max_example_number: str
        :param min_example_similarity: Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match.
        :type min_example_similarity: float
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param random_seed: Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.
        :type random_seed: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_structured_extraction_structuredprojectid_jobs_document_documentid_serialize(
            structured_project_id=structured_project_id,
            document_id=document_id,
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
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_structured_extraction_structuredprojectid_jobs_document_documentid_without_preload_content(
        self,
        structured_project_id: Annotated[
            StrictStr,
            Field(description="Unique structured extraction project identifier."),
        ],
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        temperature: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=2.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=2, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Model temperature. Controls output diversity. Ranges between 0 and 2."
            ),
        ] = None,
        top_p: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.5)],
                    Annotated[int, Field(le=1, strict=True, ge=1)],
                ]
            ],
            Field(
                description="Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive."
            ),
        ] = None,
        top_k: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit."
            ),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        max_output_tokens: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        max_example_token_number: Annotated[
            Optional[Annotated[int, Field(le=130000, strict=True, ge=0)]],
            Field(
                description="Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window."
            ),
        ] = None,
        max_example_number: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit."
            ),
        ] = None,
        min_example_similarity: Annotated[
            Optional[
                Union[
                    Annotated[float, Field(le=1.0, strict=True, ge=0.0)],
                    Annotated[int, Field(le=1, strict=True, ge=0)],
                ]
            ],
            Field(
                description="Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        random_seed: Annotated[
            Optional[StrictStr],
            Field(
                description="Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_structured_extraction_structuredprojectid_jobs_document_documentid

          Performs structured information extraction inference on the provided document as an async job.  The document must be compatible with the template of the project.  Inference **temperature** can be set in the project settings.  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain a JSON representing the extracted information.  The ***result*** field is guaranteed to conform to the template.  If the model returns an invalid response, the ***result*** contains an empty template.  In this case, the raw response is additionally included in ***rawResponse*** field,  together with the error message.  If the model does not finish normally, the job result is returned with HTTP code 206,  even when post-processing recovers usable structured information. Reaching the output token limit is reported as truncation.  #### Error Responses: `404 Not Found` - If a **Project** or **Document** with the specified ID does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Project** or access the **Document**,  or if the user's billing quota is exceeded.     #### Settings: Request settings override the project settings. Omitted settings use the project's values. New and reset projects use temperature 0.2, Top P 0.95 and Top K 20.

        :param structured_project_id: Unique structured extraction project identifier. (required)
        :type structured_project_id: str
        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param temperature: Model temperature. Controls output diversity. Ranges between 0 and 2.
        :type temperature: float
        :param top_p: Cumulative probability threshold for token sampling, from 0.5 to 1 inclusive.
        :type top_p: float
        :param top_k: Maximum number of candidate tokens, from 10 to 500 inclusive. Use 'disabled' to remove the limit.
        :type top_k: str
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param max_output_tokens: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type max_output_tokens: str
        :param max_example_token_number: Maximum number of tokens allocated to smart examples. Must be between 0 and 130000, within the model's context window.
        :type max_example_token_number: int
        :param max_example_number: Maximum number of examples to use. Given as a string: 0 for no examples, a positive integer string for a limit, or Unlimited for no count limit.
        :type max_example_number: str
        :param min_example_similarity: Minimum similarity between the document and the examples. Must be between 0 and 1. Set to 0 for any similarity and 1 for exact match.
        :type min_example_similarity: float
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param random_seed: Inference seed setting. Use a string containing a 64-bit integer for a fixed seed, or `random` to generate one for each inference.
        :type random_seed: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_structured_extraction_structuredprojectid_jobs_document_documentid_serialize(
            structured_project_id=structured_project_id,
            document_id=document_id,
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
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_structured_extraction_structuredprojectid_jobs_document_documentid_serialize(
        self,
        structured_project_id,
        document_id,
        x_organization_id,
        temperature,
        top_p,
        top_k,
        image_width,
        preferred_modality,
        max_output_tokens,
        max_example_token_number,
        max_example_number,
        min_example_similarity,
        enable_thinking,
        thinking_token_budget,
        loop_detection,
        random_seed,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if structured_project_id is not None:
            _path_params["structuredProjectId"] = structured_project_id
        if document_id is not None:
            _path_params["documentId"] = document_id
        # process the query parameters
        if temperature is not None:
            _query_params.append(("temperature", temperature))

        if top_p is not None:
            _query_params.append(("topP", top_p))

        if top_k is not None:
            _query_params.append(("topK", top_k))

        if image_width is not None:
            _query_params.append(("imageWidth", image_width))

        if preferred_modality is not None:
            _query_params.append(("preferredModality", preferred_modality))

        if max_output_tokens is not None:
            _query_params.append(("maxOutputTokens", max_output_tokens))

        if max_example_token_number is not None:
            _query_params.append(("maxExampleTokenNumber", max_example_token_number))

        if max_example_number is not None:
            _query_params.append(("maxExampleNumber", max_example_number))

        if min_example_similarity is not None:
            _query_params.append(("minExampleSimilarity", min_example_similarity))

        if enable_thinking is not None:
            _query_params.append(("enableThinking", enable_thinking))

        if thinking_token_budget is not None:
            _query_params.append(("thinkingTokenBudget", thinking_token_budget))

        if loop_detection is not None:
            _query_params.append(("loopDetection", loop_detection))

        if random_seed is not None:
            _query_params.append(("randomSeed", random_seed))

        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json", "text/plain"]
            )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/structured-extraction/{structuredProjectId}/jobs/document/{documentId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )

    @validate_call
    async def post_api_template_generation_jobs_document_documentid(
        self,
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> JobIdResponse:
        """
        post_api_template_generation_jobs_document_documentid

          Derive a template from the provided **Document** as an async job.  Potentially, this endpoint can equally be used to correct the template to conform to the NuExtract standard.  The resulting template is a JSON object that can be used as a project template.  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain the derived template.  The response is an empty template if the derivation fails.  #### Error Responses: `404 Not Found` - If a **Document** with the specified `documentId` does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Document** or if the user's billing quota is exceeded.     #### Settings: Omitted settings use template-generation defaults: thinking disabled, thinking token budget 15000, and loop detection enabled.

        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_template_generation_jobs_document_documentid_serialize(
            document_id=document_id,
            x_organization_id=x_organization_id,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            image_width=image_width,
            preferred_modality=preferred_modality,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data

    @validate_call
    async def post_api_template_generation_jobs_document_documentid_with_http_info(
        self,
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[JobIdResponse]:
        """
        post_api_template_generation_jobs_document_documentid

          Derive a template from the provided **Document** as an async job.  Potentially, this endpoint can equally be used to correct the template to conform to the NuExtract standard.  The resulting template is a JSON object that can be used as a project template.  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain the derived template.  The response is an empty template if the derivation fails.  #### Error Responses: `404 Not Found` - If a **Document** with the specified `documentId` does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Document** or if the user's billing quota is exceeded.     #### Settings: Omitted settings use template-generation defaults: thinking disabled, thinking token budget 15000, and loop detection enabled.

        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_template_generation_jobs_document_documentid_serialize(
            document_id=document_id,
            x_organization_id=x_organization_id,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            image_width=image_width,
            preferred_modality=preferred_modality,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )

    @validate_call
    async def post_api_template_generation_jobs_document_documentid_without_preload_content(
        self,
        document_id: Annotated[
            StrictStr, Field(description="Unique document identifier.")
        ],
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
            ),
        ] = None,
        enable_thinking: Annotated[
            Optional[StrictBool], Field(description="Enable thinking/reasoning.")
        ] = None,
        thinking_token_budget: Annotated[
            Optional[StrictStr],
            Field(
                description="Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled."
            ),
        ] = None,
        loop_detection: Annotated[
            Optional[StrictBool],
            Field(description="Stop the generation when the model repeats itself."),
        ] = None,
        image_width: Annotated[
            Optional[StrictStr],
            Field(
                description="Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed."
            ),
        ] = None,
        preferred_modality: Annotated[
            Optional[StrictStr],
            Field(
                description="Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent."
            ),
        ] = None,
        timeout: Annotated[
            Optional[StrictStr],
            Field(
                description="Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h"
            ),
        ] = None,
        low_priority: Annotated[
            Optional[StrictBool],
            Field(
                description="Submit this job with lower scheduling priority in the job queue and inference engine."
            ),
        ] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)], Annotated[StrictFloat, Field(gt=0)]
            ],
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """
        post_api_template_generation_jobs_document_documentid

          Derive a template from the provided **Document** as an async job.  Potentially, this endpoint can equally be used to correct the template to conform to the NuExtract standard.  The resulting template is a JSON object that can be used as a project template.  #### Response:  Returns a JSON containing the job ID that can be used to retrieve the job status and results.   If the job is completed successfully, the job's output data will contain the derived template.  The response is an empty template if the derivation fails.  #### Error Responses: `404 Not Found` - If a **Document** with the specified `documentId` does not exist.  `403 Forbidden` - If the user does not have permission to run inference on this **Document** or if the user's billing quota is exceeded.     #### Settings: Omitted settings use template-generation defaults: thinking disabled, thinking token budget 15000, and loop detection enabled.

        :param document_id: Unique document identifier. (required)
        :type document_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param enable_thinking: Enable thinking/reasoning.
        :type enable_thinking: bool
        :param thinking_token_budget: Maximum number of tokens for the corresponding budget (output or thinking). Given as a string: a strictly positive integer string, or Unlimited for no limit; zero is invalid. The thinking budget is only used when thinking is enabled.
        :type thinking_token_budget: str
        :param loop_detection: Stop the generation when the model repeats itself.
        :type loop_detection: bool
        :param image_width: Original standalone images only (not PDF/TIFF or converted pages). Use automatic for a 1920 px short side, original to preserve the upload, or a positive integer for the upright image width in pixels. Aspect ratio is preserved; upscaling is allowed.
        :type image_width: str
        :param preferred_modality: Preferred document modality: image, text, or image_and_text. Falls back to the available modalities when the preferred kind is absent.
        :type preferred_modality: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """  # noqa: E501
        _param = self._post_api_template_generation_jobs_document_documentid_serialize(
            document_id=document_id,
            x_organization_id=x_organization_id,
            enable_thinking=enable_thinking,
            thinking_token_budget=thinking_token_budget,
            loop_detection=loop_detection,
            image_width=image_width,
            preferred_modality=preferred_modality,
            timeout=timeout,
            low_priority=low_priority,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "JobIdResponse",
            "400": "str",
            "default": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _post_api_template_generation_jobs_document_documentid_serialize(
        self,
        document_id,
        x_organization_id,
        enable_thinking,
        thinking_token_budget,
        loop_detection,
        image_width,
        preferred_modality,
        timeout,
        low_priority,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {}

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if document_id is not None:
            _path_params["documentId"] = document_id
        # process the query parameters
        if enable_thinking is not None:
            _query_params.append(("enableThinking", enable_thinking))

        if thinking_token_budget is not None:
            _query_params.append(("thinkingTokenBudget", thinking_token_budget))

        if loop_detection is not None:
            _query_params.append(("loopDetection", loop_detection))

        if image_width is not None:
            _query_params.append(("imageWidth", image_width))

        if preferred_modality is not None:
            _query_params.append(("preferredModality", preferred_modality))

        if timeout is not None:
            _query_params.append(("timeout", timeout))

        if low_priority is not None:
            _query_params.append(("lowPriority", low_priority))

        # process the header parameters
        if x_organization_id is not None:
            self.api_client._set_header(
                _header_params, "x-organization-id", x_organization_id
            )
        # process the form parameters
        # process the body parameter

        # set the HTTP header `Accept`
        if not any(key.lower() == "accept" for key in _header_params):
            _header_params["Accept"] = self.api_client.select_header_accept(
                ["application/json", "text/plain"]
            )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/template-generation/jobs/document/{documentId}",
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth,
        )
