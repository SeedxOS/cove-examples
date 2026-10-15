-- A first Lua script. Run it with: lua hello.lua
-- Or start an interactive prompt with: lua

local function greet(name)
  return "Hello, " .. name .. "!"
end

local tools = { "Lua", "SQLite", "jq", "ripgrep", "Git" }

print(greet("Lua on Cove"))
for index, tool in ipairs(tools) do
  print(string.format("%d. %s", index, tool))
end

local squares = {}
for n = 1, 5 do
  squares[#squares + 1] = tostring(n * n)
end
print("Squares: " .. table.concat(squares, ", "))
print(_VERSION)
