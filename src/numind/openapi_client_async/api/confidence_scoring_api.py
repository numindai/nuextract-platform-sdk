"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

from typing import Annotated, Any, Dict, List, Optional, Tuple, Union

from pydantic import (
    Field,
    StrictBool,
    StrictBytes,
    StrictFloat,
    StrictInt,
    StrictStr,
    validate_call,
)

from numind.api_response import ApiResponse
from numind.models.confidence_response import ConfidenceResponse
from numind.models.content_project_settings_response_image_width import (
    ContentProjectSettingsResponseImageWidth,
)
from numind.models.content_project_settings_response_rasterization_dpi import (
    ContentProjectSettingsResponseRasterizationDPI,
)
from numind.models.file_confidence_parameters import FileConfidenceParameters
from numind.models.job_id_response import JobIdResponse
from numind.openapi_client_async.api_client import ApiClient, RequestSerialized
from numind.openapi_client_async.rest import RESTResponseType


class ConfidenceScoringApi:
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
    async def get_api_confidence_scoring_jobs_confidencejobid(
        self,
        confidence_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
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
    ) -> ConfidenceResponse:
        """
        get_api_confidence_scoring_jobs_confidencejobid

        Retrieve a completed confidence job's scores, input/output/total token counts, aggregate log probability and probability, finish reason and model. Scores mirror the extraction tree, with generated list completeness scores. `outputProb` is the geometric mean of the recalibrated scores. `logprobs` is the sum of the original marker log probabilities. A pending or running job returns `400` with `JobNotCompleted`. Failed, timed-out and canceled jobs use the common job errors.

        :param confidence_job_id: (required)
        :type confidence_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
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
        _param = self._get_api_confidence_scoring_jobs_confidencejobid_serialize(
            confidence_job_id=confidence_job_id,
            x_organization_id=x_organization_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "ConfidenceResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "409": "Error",
            "429": "Error",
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
    async def get_api_confidence_scoring_jobs_confidencejobid_with_http_info(
        self,
        confidence_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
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
    ) -> ApiResponse[ConfidenceResponse]:
        """
        get_api_confidence_scoring_jobs_confidencejobid

        Retrieve a completed confidence job's scores, input/output/total token counts, aggregate log probability and probability, finish reason and model. Scores mirror the extraction tree, with generated list completeness scores. `outputProb` is the geometric mean of the recalibrated scores. `logprobs` is the sum of the original marker log probabilities. A pending or running job returns `400` with `JobNotCompleted`. Failed, timed-out and canceled jobs use the common job errors.

        :param confidence_job_id: (required)
        :type confidence_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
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
        _param = self._get_api_confidence_scoring_jobs_confidencejobid_serialize(
            confidence_job_id=confidence_job_id,
            x_organization_id=x_organization_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "ConfidenceResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "409": "Error",
            "429": "Error",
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
    async def get_api_confidence_scoring_jobs_confidencejobid_without_preload_content(
        self,
        confidence_job_id: StrictStr,
        x_organization_id: Annotated[
            Optional[StrictStr],
            Field(
                description="Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key."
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
        get_api_confidence_scoring_jobs_confidencejobid

        Retrieve a completed confidence job's scores, input/output/total token counts, aggregate log probability and probability, finish reason and model. Scores mirror the extraction tree, with generated list completeness scores. `outputProb` is the geometric mean of the recalibrated scores. `logprobs` is the sum of the original marker log probabilities. A pending or running job returns `400` with `JobNotCompleted`. Failed, timed-out and canceled jobs use the common job errors.

        :param confidence_job_id: (required)
        :type confidence_job_id: str
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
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
        _param = self._get_api_confidence_scoring_jobs_confidencejobid_serialize(
            confidence_job_id=confidence_job_id,
            x_organization_id=x_organization_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index,
        )

        _response_types_map: Dict[str, Optional[str]] = {
            "200": "ConfidenceResponse",
            "400": "Error",
            "401": "Error",
            "403": "Error",
            "404": "Error",
            "409": "Error",
            "429": "Error",
            "500": "Error",
        }
        response_data = await self.api_client.call_api(
            *_param, _request_timeout=_request_timeout
        )
        return response_data.response

    def _get_api_confidence_scoring_jobs_confidencejobid_serialize(
        self,
        confidence_job_id,
        x_organization_id,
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
        if confidence_job_id is not None:
            _path_params["confidenceJobId"] = confidence_job_id
        # process the query parameters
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
            method="GET",
            resource_path="/api/confidence-scoring/jobs/{confidenceJobId}",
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
    async def post_api_confidence_scoring_jobs(
        self,
        file: Annotated[
            Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]],
            Field(description="Target file to convert into a document."),
        ],
        parameters: FileConfidenceParameters,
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
        rasterization_dpi: Optional[
            ContentProjectSettingsResponseRasterizationDPI
        ] = None,
        image_width: Optional[ContentProjectSettingsResponseImageWidth] = None,
        example_files: Annotated[
            Optional[
                List[Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]]]
            ],
            Field(
                description="Example files in the same order as parameters.exampleExtractions, one per result."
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
        post_api_confidence_scoring_jobs

        Start confidence inference by uploading all inputs, without a project. Send multipart `file`, a JSON `parameters` part, optional `rasterizationDPI` and `imageWidth`, and optional repeated `exampleFiles` parts. The `parameters.exampleExtractions` array contains extraction objects, one per example file in the same order. No example selection is performed. The optional `parameters.settings.preferredModality` selects document content in the same way as extraction. Optional `parameters.settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1).  ```json {\"template\":{\"total\":\"string\"},\"extraction\":{\"total\":\"120 €\"},\"instructions\":\"Read the total.\",\"exampleExtractions\":[{\"total\":\"50 €\"}]} ```  ```bash curl -X POST \"$BASE_URL/api/confidence-scoring/jobs\" \\   -H \"Authorization: Bearer $API_KEY\" \\   -F 'file=@invoice.pdf' \\   -F 'parameters={\"template\":{\"total\":\"string\"},\"extraction\":{\"total\":\"120 €\"},\"exampleExtractions\":[{\"total\":\"50 €\"}]};type=application/json' \\   -F 'exampleFiles=@example.pdf' ``` Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param file: Target file to convert into a document. (required)
        :type file: bytes
        :param parameters: (required)
        :type parameters: FileConfidenceParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param rasterization_dpi:
        :type rasterization_dpi: ContentProjectSettingsResponseRasterizationDPI
        :param image_width:
        :type image_width: ContentProjectSettingsResponseImageWidth
        :param example_files: Example files in the same order as parameters.exampleExtractions, one per result.
        :type example_files: List[bytes]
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
        _param = self._post_api_confidence_scoring_jobs_serialize(
            file=file,
            parameters=parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            example_files=example_files,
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
    async def post_api_confidence_scoring_jobs_with_http_info(
        self,
        file: Annotated[
            Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]],
            Field(description="Target file to convert into a document."),
        ],
        parameters: FileConfidenceParameters,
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
        rasterization_dpi: Optional[
            ContentProjectSettingsResponseRasterizationDPI
        ] = None,
        image_width: Optional[ContentProjectSettingsResponseImageWidth] = None,
        example_files: Annotated[
            Optional[
                List[Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]]]
            ],
            Field(
                description="Example files in the same order as parameters.exampleExtractions, one per result."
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
        post_api_confidence_scoring_jobs

        Start confidence inference by uploading all inputs, without a project. Send multipart `file`, a JSON `parameters` part, optional `rasterizationDPI` and `imageWidth`, and optional repeated `exampleFiles` parts. The `parameters.exampleExtractions` array contains extraction objects, one per example file in the same order. No example selection is performed. The optional `parameters.settings.preferredModality` selects document content in the same way as extraction. Optional `parameters.settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1).  ```json {\"template\":{\"total\":\"string\"},\"extraction\":{\"total\":\"120 €\"},\"instructions\":\"Read the total.\",\"exampleExtractions\":[{\"total\":\"50 €\"}]} ```  ```bash curl -X POST \"$BASE_URL/api/confidence-scoring/jobs\" \\   -H \"Authorization: Bearer $API_KEY\" \\   -F 'file=@invoice.pdf' \\   -F 'parameters={\"template\":{\"total\":\"string\"},\"extraction\":{\"total\":\"120 €\"},\"exampleExtractions\":[{\"total\":\"50 €\"}]};type=application/json' \\   -F 'exampleFiles=@example.pdf' ``` Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param file: Target file to convert into a document. (required)
        :type file: bytes
        :param parameters: (required)
        :type parameters: FileConfidenceParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param rasterization_dpi:
        :type rasterization_dpi: ContentProjectSettingsResponseRasterizationDPI
        :param image_width:
        :type image_width: ContentProjectSettingsResponseImageWidth
        :param example_files: Example files in the same order as parameters.exampleExtractions, one per result.
        :type example_files: List[bytes]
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
        _param = self._post_api_confidence_scoring_jobs_serialize(
            file=file,
            parameters=parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            example_files=example_files,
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
    async def post_api_confidence_scoring_jobs_without_preload_content(
        self,
        file: Annotated[
            Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]],
            Field(description="Target file to convert into a document."),
        ],
        parameters: FileConfidenceParameters,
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
        rasterization_dpi: Optional[
            ContentProjectSettingsResponseRasterizationDPI
        ] = None,
        image_width: Optional[ContentProjectSettingsResponseImageWidth] = None,
        example_files: Annotated[
            Optional[
                List[Union[StrictBytes, StrictStr, Tuple[StrictStr, StrictBytes]]]
            ],
            Field(
                description="Example files in the same order as parameters.exampleExtractions, one per result."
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
        post_api_confidence_scoring_jobs

        Start confidence inference by uploading all inputs, without a project. Send multipart `file`, a JSON `parameters` part, optional `rasterizationDPI` and `imageWidth`, and optional repeated `exampleFiles` parts. The `parameters.exampleExtractions` array contains extraction objects, one per example file in the same order. No example selection is performed. The optional `parameters.settings.preferredModality` selects document content in the same way as extraction. Optional `parameters.settings.confidenceRecalibrationTemperature` adjusts each score before aggregation (`0 < t <= 10`, default 1).  ```json {\"template\":{\"total\":\"string\"},\"extraction\":{\"total\":\"120 €\"},\"instructions\":\"Read the total.\",\"exampleExtractions\":[{\"total\":\"50 €\"}]} ```  ```bash curl -X POST \"$BASE_URL/api/confidence-scoring/jobs\" \\   -H \"Authorization: Bearer $API_KEY\" \\   -F 'file=@invoice.pdf' \\   -F 'parameters={\"template\":{\"total\":\"string\"},\"extraction\":{\"total\":\"120 €\"},\"exampleExtractions\":[{\"total\":\"50 €\"}]};type=application/json' \\   -F 'exampleFiles=@example.pdf' ``` Returns a job ID immediately. Poll `GET /api/jobs/{jobId}/status`, then read `GET /api/confidence-scoring/jobs/{jobId}`. Jobs also support the common job event stream. `timeout` and `lowPriority` follow the other inference endpoints. Confidence calls are free. Token counts are recorded for usage reporting.

        :param file: Target file to convert into a document. (required)
        :type file: bytes
        :param parameters: (required)
        :type parameters: FileConfidenceParameters
        :param x_organization_id: Optional organization to use for this request.   No header means that the user personal account will be used.   This token is *only* used by the _frontend_ application and *will be ignored if used with the API*. When using the api, the organization used will be the one of the api key.
        :type x_organization_id: str
        :param timeout: Execution timeout for the async inference job, counted from its submission, time waiting in the queue included. If omitted, the server default of 60m is used.   If provided below the server-configured minimum (5m by default), the effective timeout is clamped to that minimum.   Format examples: 1000ms, 10s, 1m, 1h
        :type timeout: str
        :param low_priority: Submit this job with lower scheduling priority in the job queue and inference engine.
        :type low_priority: bool
        :param rasterization_dpi:
        :type rasterization_dpi: ContentProjectSettingsResponseRasterizationDPI
        :param image_width:
        :type image_width: ContentProjectSettingsResponseImageWidth
        :param example_files: Example files in the same order as parameters.exampleExtractions, one per result.
        :type example_files: List[bytes]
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
        _param = self._post_api_confidence_scoring_jobs_serialize(
            file=file,
            parameters=parameters,
            x_organization_id=x_organization_id,
            timeout=timeout,
            low_priority=low_priority,
            rasterization_dpi=rasterization_dpi,
            image_width=image_width,
            example_files=example_files,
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

    def _post_api_confidence_scoring_jobs_serialize(
        self,
        file,
        parameters,
        x_organization_id,
        timeout,
        low_priority,
        rasterization_dpi,
        image_width,
        example_files,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
            "exampleFiles": "csv",
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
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
        if file is not None:
            _files["file"] = file
        if parameters is not None:
            _form_params.append(("parameters", parameters))
        if rasterization_dpi is not None:
            _form_params.append(("rasterizationDPI", rasterization_dpi))
        if image_width is not None:
            _form_params.append(("imageWidth", image_width))
        if example_files is not None:
            _files["exampleFiles"] = example_files
        # process the body parameter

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
                ["multipart/form-data"]
            )
            if _default_content_type is not None:
                self.api_client._set_header(
                    _header_params, "Content-Type", _default_content_type
                )

        # authentication setting
        _auth_settings: List[str] = ["oauth2Auth"]

        return self.api_client.param_serialize(
            method="POST",
            resource_path="/api/confidence-scoring/jobs",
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
