local BasePlugin = require "kong.plugins.base_plugin"
local CustomHeaderHandler = BasePlugin:extend()

CustomHeaderHandler.PRIORITY = 1000
CustomHeaderHandler.VERSION = "1.0.0"

function CustomHeaderHandler:new()
  CustomHeaderHandler.super.new(self, "custom-header")
end

-- Runs in the response phase
function CustomHeaderHandler:header_filter(conf)
  CustomHeaderHandler.super.header_filter(self)
  ngx.header["X-Custom-Plugin"] = "Hello from my plugin!"
end

return CustomHeaderHandler
