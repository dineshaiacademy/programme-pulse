param location string

resource plan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: 'plan-programme-pulse'
  location: location
  kind: 'linux'
  sku: { name: 'F1' }
  properties: { reserved: true }
}

resource site 'Microsoft.Web/sites@2023-12-01' = {
  name: 'programme-pulse-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    serverFarmId: plan.id
    httpsOnly: true
    siteConfig: {
      linuxFxVersion: 'PYTHON|3.13'
      minTlsVersion: '1.2'
      appCommandLine: 'python -m uvicorn app.main:app --host 0.0.0.0 --port 8000'
    }
  }
}

output url string = 'https://${site.properties.defaultHostName}'
