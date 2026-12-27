"""Generated gRPC server adapter. DO NOT EDIT."""

from dataclasses import dataclass
from typing import Any, cast

import grpc

from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment.environment import AdmissionLifecycle

import inventory_service_api.generated.proto.inventoryserviceapi.inventoryserviceapi.generated_pb2_grpc as inventory_service_api_grpc_api
import inventory_service_api.generated.proto.inventoryserviceapi.processorderitem.processorderitem_pb2 as process_inventory_item_grpc_messages


@dataclass(slots=True)
class GrpcHandlers:
    process_inventory_item: Any = None


class _InventoryServiceApiServicer(inventory_service_api_grpc_api.InventoryServiceApiServicer):
    def __init__(self, handlers: GrpcHandlers) -> None:
        self._process_inventory_item_handler = handlers.process_inventory_item

    async def ProcessOrderItem(
        self,
        request: process_inventory_item_grpc_messages.ProcessOrderItemRequest,
        context: grpc.aio.ServicerContext[
            process_inventory_item_grpc_messages.ProcessOrderItemRequest,
            process_inventory_item_grpc_messages.ProcessOrderItemResponse,
        ],
    ) -> process_inventory_item_grpc_messages.ProcessOrderItemResponse:
        response = await self._process_inventory_item_handler(request, context)
        if response is None:
            return process_inventory_item_grpc_messages.ProcessOrderItemResponse()
        return cast(process_inventory_item_grpc_messages.ProcessOrderItemResponse, response)


class GrpcServer(AdmissionLifecycle):
    def __init__(
        self,
        host: str,
        port: int,
        handlers: GrpcHandlers,
    ) -> None:
        self._server = grpc.aio.server()
        inventory_service_api_grpc_api.add_InventoryServiceApiServicer_to_server(  # type: ignore[no-untyped-call]
            _InventoryServiceApiServicer(handlers),
            self._server,
        )
        self._server.add_insecure_port(f"{host}:{port}")

    async def start(self, ctx: Context) -> None:
        del ctx
        await self._server.start()

    async def stop_admission(self, ctx: Context) -> None:
        # grpc.aio immediately rejects new RPCs, then gives accepted RPCs the
        # remaining service shutdown budget to finish.
        await self._server.stop(grace=ctx.time_left)

    async def stop(self, ctx: Context) -> None:
        await self.stop_admission(ctx)
