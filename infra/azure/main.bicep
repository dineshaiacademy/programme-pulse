// The Azure equivalent of infra/aws. Checked with a preview, not deployed in this demo.
targetScope = 'subscription'

param location string = 'centralindia'

resource group 'Microsoft.Resources/resourceGroups@2024-03-01' = {
  name: 'rg-programme-pulse-staging'
  location: location
}

module app 'app.bicep' = {
  name: 'programme-pulse'
  scope: group
  params: { location: location }
}

output url string = app.outputs.url
