# Single Sign-On (SSO) Authentication

L2M Manage supports Single Sign-On (SSO) authentication methods such as OIDC, SAML, and CAS. This allows users to log in using their existing credentials from an external identity provider.

One SSO method is active at a time, and the login page labels its SSO button with the protocol in use, e.g. `Log in with OIDC`. To name the identity provider instead, e.g. `Log in with Okta`, set `--external-auth-provider-name`.

Platform administrators configure OIDC, SAML or CAS and attribute mappings in **Settings > Authentication & SSO**. Use the HTTPS callback registered with your identity provider. When accessing the console through an SSH tunnel, enter the registered domain instead of a loopback address. For CAS, allow the dynamic `l2m_manage_cas_state` parameter in the service URL. Saving client secrets or private keys requires a [Settings encryption key (automatic or `L2M_MANAGE_SYSTEM_SETTINGS_KEY`)](../environment-variables.md#authentication-security).

Before enabling or switching SSO, verify local administrator access in a separate browser session. Test the configuration, save it, then verify sign-in and sign-out. A connection check alone cannot verify a user's identity or permissions. Existing accounts can prevent a change to the identity provider or username mapping. If the deployment specifies SSO options, the entire SSO group is read-only. Removing those options does not automatically reactivate settings suspended by the deployment.

## Move SSO from deployment options to Settings

Keep managing SSO through deployment options if you rely on group sync, disabled TLS verification (`--external-auth-insecure-skip-tls-verify`), custom SAML security settings (`--saml-security`) or a custom post-logout redirect key (`--external-auth-post-logout-redirect-key`). Settings cannot carry these options over. Before migrating, also check that your provider URLs use HTTPS and contain no query strings.

During a read-only upgrade, keep the identity provider, username mapping, OIDC client ID (`--oidc-client-id`), UserInfo behavior (`--oidc-skip-userinfo`) and SAML SP entity ID (`--saml-sp-entity-id`) unchanged. If any of these conflict with the recorded identity, the Server refuses to start. Restore the original options and restart the Server to continue the upgrade. For an intentional change, finish the upgrade and lift read-only mode first.

1. Keep the existing SSO options and start the new L2M Manage version at least once **before removing them**. For a rolling upgrade, finish upgrading all Servers and lift `L2M_MANAGE_SYSTEM_SETTINGS_READ_ONLY` with those options still in place. L2M Manage records the active provider and username mapping without copying deployment secrets.
2. Sign in as a local administrator. Remove all SSO options from the deployment and restart the Servers. New SSO sign-ins are unavailable until you enable SSO in Settings.
3. In **Settings > Authentication & SSO**, enter or review the same configuration, supply any missing credentials, and enable and save it. Verify sign-in with an existing account.

If accounts already exist for this protocol, L2M Manage rejects a different or unrecorded identity with HTTP 409. If you skipped step 1, restore the original options, restart and repeat the steps. If the deployment temporarily took over an existing Settings configuration, you can re-enable it only when its identity matches the last one used by the deployment.

## OIDC

Any authentication provider that supports OIDC can be configured. The `email`, `name`, and `picture` claims are used if available. The allowed redirect URI should include `<server-url>/auth/oidc/callback`.

If your OIDC provider uses a certificate issued by a private or corporate CA, see [Additional Trusted CAs](../installation/installation.md#additional-trusted-cas) for how to mount CA certificates into the L2M Manage container.

The following CLI flags are available for OIDC configuration:

| <div style="width:180px">Flag</div>                   | Description                                                                                                                                                          |
|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `--oidc-issuer`                                       | Tenant-specific OIDC issuer URL (for example, `https://login.microsoftonline.com/<tenant-id>/v2.0` for Microsoft Entra ID). OIDC discovery under `<issuer>/.well-known/openid-configuration` is used to load provider metadata; multi-tenant issuer templates containing `{tenantid}` (such as `/common/`) are rejected. |
| `--oidc-client-id`                                    | OIDC client ID.                                                                                                                                                      |
| `--oidc-client-secret`                                | OIDC client secret.                                                                                                                                                  |
| `--oidc-redirect-uri`                                 | The redirect URI configured in your OIDC application. This must be set to `<server-url>/auth/oidc/callback`.                                                         |
| `--oidc-pkce` (Optional)                              | Enable PKCE with `S256` if your provider requires it. Disabled by default for compatibility. Keep the client secret configured.                                      |
| `--external-auth-provider-name` (Optional)            | Name of the identity provider shown on the login page's SSO button, e.g., `Okta`. Defaults to `OIDC` when unset.                                                     |
| `--external-auth-name` (Optional)                     | Mapping of OIDC user information to username, e.g., `preferred_username`. By default, the `email` claim is used if available (falling back to `sub`). When `email` is used as the username, logins are rejected if the provider reports an unverified `email_verified` or `xms_edov` claim. |
| `--external-auth-full-name` (Optional)                | Mapping of OIDC user information to user's full name. Multiple elements can be combined, e.g., `name` or `firstName+lastName`. By default, the `name` claim is used. |
| `--external-auth-avatar-url` (Optional)               | Mapping of OIDC user information to user's avatar URL. By default, the `picture` claim is used if available.                                                         |
| `--external-auth-default-inactive` (Optional)         | Prevents new SSO users from being activated by default.                                                                                                              |
| `--external-auth-post-logout-redirect-key` (Optional) | Generic parameter name for post-logout redirection across different IdPs (e.g., Auth0 `returnTo`). Applied to both OIDC and SAML.                                    |

You can also set these options via environment variables instead of CLI flags:

```bash
L2M_MANAGE_OIDC_ISSUER="your-oidc-issuer-url"
L2M_MANAGE_OIDC_CLIENT_ID="your-client-id"
L2M_MANAGE_OIDC_CLIENT_SECRET="your-client-secret"
L2M_MANAGE_OIDC_REDIRECT_URI="{your-server-url}/auth/oidc/callback"
# Optional
L2M_MANAGE_OIDC_PKCE=true
L2M_MANAGE_EXTERNAL_AUTH_PROVIDER_NAME="Okta"
L2M_MANAGE_EXTERNAL_AUTH_NAME="email"
L2M_MANAGE_EXTERNAL_AUTH_FULL_NAME="name"
L2M_MANAGE_EXTERNAL_AUTH_AVATAR_URL="picture"
L2M_MANAGE_EXTERNAL_AUTH_DEFAULT_INACTIVE="true"
L2M_MANAGE_EXTERNAL_AUTH_POST_LOGOUT_REDIRECT_KEY="returnTo"  # e.g., for Auth0
```

### Example: Integrate with Auth0 OIDC

To configure L2M Manage with Auth0 as the OIDC provider:

1. Go to [auth0](https://auth0.com) and create a new application with type `Regular Web Applications`.



2. Get the `Domain`, `Client ID`, and `Client Secret` from the application settings.



3. Add `<your-server-url>/auth/oidc/callback` in the Allowed Callback URLs. Adapt the URL to match your server's URL.

4. In Allowed Logout URLs, add `<your-server-url>/` (or your desired post-logout URL).



Then, run L2M Manage with relevant OIDC configuration. The following example uses Docker with CUDA:

```bash
sudo docker run -d --name l2m-manage \
    --restart=unless-stopped \
    --privileged \
    --network=host \
    --volume /var/run/docker.sock:/var/run/docker.sock \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    --volume /path/to/custom-root-ca.crt:/usr/local/share/ca-certificates/custom-root-ca.crt:ro \
    --runtime nvidia \
    -e L2M_MANAGE_OIDC_ISSUER="https://<your-auth0-domain>" \
    -e L2M_MANAGE_OIDC_CLIENT_ID="<your-client-id>" \
    -e L2M_MANAGE_OIDC_CLIENT_SECRET="<your-client-secret>" \
    -e L2M_MANAGE_OIDC_REDIRECT_URI="<your-server-url>/auth/oidc/callback" \
    l2m-manage/l2m-manage
```

!!! note

    The custom CA certificate mount is only required when your OIDC provider is signed by a private CA. Public OIDC providers such as Auth0 typically do not require it.

## SAML

L2M Manage supports SAML authentication for Single Sign-On (SSO). This allows users to log in using their existing credentials from an external identity provider that supports SAML.

The following CLI flags are available for SAML configuration:

| <div style="width:180px">Flag</div>           | Description                                                                                                                                                                                                                                                    |
|-----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `--saml-idp-server-url`                       | SAML Identity Provider server URL.                                                                                                                                                                                                                             |
| `--saml-idp-entity-id`                        | SAML Identity Provider entity ID.                                                                                                                                                                                                                              |
| `--saml-idp-x509-cert`                        | SAML Identity Provider X.509 certificate.                                                                                                                                                                                                                      |
| `--saml-sp-entity-id`                         | SAML Service Provider entity ID.                                                                                                                                                                                                                               |
| `--saml-sp-acs-url`                           | SAML Service Provider Assertion Consumer Service URL. It should be set to `<l2m-manage-server-url>/auth/saml/callback`.                                                                                                                                          |
| `--saml-sp-x509-cert`                         | SAML Service Provider X.509 certificate.                                                                                                                                                                                                                       |
| `--saml-sp-private-key`                       | SAML Service Provider private key.                                                                                                                                                                                                                             |
| `--saml-idp-logout-url` (Optional)            | SAML Identity Provider Single Logout endpoint URL.                                                                                                                                                                                                             |
| `--saml-sp-slo-url` (Optional)                | SAML Service Provider Single Logout Service callback URL (e.g., `<server-url>/auth/saml/logout/callback`).                                                                                                                                                     |
| `--saml-sp-attribute-prefix` (Optional)       | SAML Service Provider attribute prefix, which is used for fetching the attributes that are specified by --external-auth-\*. e.g., 'http://schemas.auth0.com/'.                                                                                                 |
| `--saml-security` (Optional)                  | SAML security settings in JSON format.                                                                                                                                                                                                                         |
| `--external-auth-provider-name` (Optional)    | Name of the identity provider shown on the login page's SSO button, e.g., `Okta`. Defaults to `SAML` when unset.                                                                                                                                               |
| `--external-auth-name` (Optional)             | Mapping of SAML user information to username. You must configure the full attribute name like 'http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress' or simplify with 'emailaddress' by '--saml-sp-attribute-prefix'.                            |
| `--external-auth-full-name` (Optional)        | Mapping of SAML user information to user's full name. Multiple elements can be combined. You must configure the full attribute name like 'http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name' or simplify with 'name' by '--saml-sp-attribute-prefix'. |
| `--external-auth-avatar-url` (Optional)       | Mapping of SAML user information to user's avatar URL. You must configure the full attribute name like 'http://schemas.auth0.com/picture' or simplify with 'picture' by '--saml-sp-attribute-prefix'.                                                          |
| `--external-auth-default-inactive` (Optional) | Prevents new SSO users from being activated by default.                                                                                                                                                                                                        |

You can also set these options via environment variables instead of CLI flags:

```bash
L2M_MANAGE_SAML_IDP_SERVER_URL="https://idp.example.com"
L2M_MANAGE_SAML_IDP_ENTITY_ID="your-idp-entity-id"
L2M_MANAGE_SAML_IDP_X509_CERT="your-idp-x509-cert"
L2M_MANAGE_SAML_SP_ENTITY_ID="your-sp-entity-id"
L2M_MANAGE_SAML_SP_ACS_URL="{your-server-url}/auth/saml/callback"
L2M_MANAGE_SAML_SP_X509_CERT="your-sp-x509-cert"
L2M_MANAGE_SAML_SP_PRIVATE_KEY="your-sp-private-key"
# Optional
L2M_MANAGE_SAML_SP_ATTRIBUTE_PREFIX="http://schemas.auth0.com/"
L2M_MANAGE_SAML_SECURITY="{}"
L2M_MANAGE_EXTERNAL_AUTH_PROVIDER_NAME="Okta"
L2M_MANAGE_EXTERNAL_AUTH_NAME="emailaddress"
L2M_MANAGE_EXTERNAL_AUTH_FULL_NAME="name"
L2M_MANAGE_EXTERNAL_AUTH_AVATAR_URL="picture"
L2M_MANAGE_EXTERNAL_AUTH_DEFAULT_INACTIVE="true"
L2M_MANAGE_SAML_IDP_LOGOUT_URL="https://idp.example.com/saml/slo"  # if IdP supports SLO
L2M_MANAGE_SAML_SP_SLO_URL="{your-server-url}/auth/saml/logout/callback"
L2M_MANAGE_EXTERNAL_AUTH_POST_LOGOUT_REDIRECT_KEY="returnTo"  # optional, adds a post-logout parameter for compatible IdPs
```

### Example: Integrate with Auth0 SAML

To configure L2M Manage with Auth0 as the SAML provider:

1. Go to [auth0](https://auth0.com) and create a new application with type `Regular Web Applications`.



2. Get the `Domain` from the application settings and add `<your-server-url>/auth/saml/callback` in the Allowed Callback URLs. Adapt the URL to match your server's URL.



3. In **Advanced Settings → Certificates**, copy the IdP `X.509 Certificate`.



4. In **Endpoints** tab, find the `SAML Protocol URL`, which is your IdP server URL.



5. Generate SP certificate and private key:

```bash
openssl req -x509 -newkey rsa:2048 -keyout myservice.key -out myservice.cert -days 365 -nodes -subj "/CN=myservice.example.com"
```

!!! note

    myservice.cert and myservice.key will be used for the SP configuration.

6. Run L2M Manage with relevant SAML configuration. The following example uses Docker with CUDA:

```bash
SP_CERT="$(cat myservice.cert)"
SP_PRIVATE_KEY="$(cat myservice.key)"
SP_ATTRIBUTE_PREFIX="http://schemas.auth0.com/"

sudo docker run -d --name l2m-manage \
    --restart=unless-stopped \
    --privileged \
    --network=host \
    --volume /var/run/docker.sock:/var/run/docker.sock \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    --runtime nvidia \
    -e L2M_MANAGE_SAML_IDP_SERVER_URL="<auth0-saml-protocol-url>" \
    -e L2M_MANAGE_SAML_IDP_ENTITY_ID="urn:<auth0-domain>" \
    -e L2M_MANAGE_SAML_IDP_X509_CERT="<auth0-x509-cert>" \
    -e L2M_MANAGE_SAML_SP_ENTITY_ID="urn:l2m_manage:sp" \
    -e L2M_MANAGE_SAML_SP_ACS_URL="<your-l2m-manage-server-url>/auth/saml/callback" \
    -e L2M_MANAGE_SAML_SP_X509_CERT="$SP_CERT" \
    -e L2M_MANAGE_SAML_SP_PRIVATE_KEY="$SP_PRIVATE_KEY" \
    -e L2M_MANAGE_SAML_SP_ATTRIBUTE_PREFIX="$SP_ATTRIBUTE_PREFIX" \
    -e L2M_MANAGE_SAML_IDP_LOGOUT_URL="<idp-slo-url-if-available>" \
    -e L2M_MANAGE_SAML_SP_SLO_URL="<your-l2m-manage-server-url>/auth/saml/logout/callback" \
    -e L2M_MANAGE_EXTERNAL_AUTH_POST_LOGOUT_REDIRECT_KEY="returnTo" \
    l2m-manage/l2m-manage
```

!!! note

    Not all IdPs provide standard SAML Single Logout (SLO). Auth0 SAML connections commonly do not expose `singleLogoutService`. If unavailable, L2M Manage will still clear local sessions on logout; for full browser sign-out with Auth0, consider using its OIDC `v2/logout` with `client_id` and `returnTo` allowed.

## CAS

For CAS configured in Settings, start sign-in from the HTTPS host that receives the callback. Only a configured HTTPS external Server URL lets you leave the callback blank. Otherwise, verify and save the suggested HTTPS callback or enter the URL registered with your CAS server.

!!! note

    Modern Apereo CAS servers ship modules for OIDC and SAML2 alongside the native CAS protocol. If your CAS server has either enabled, you can also wire it up via the [OIDC](#oidc) or [SAML](#saml) section above — capability is the same; pick whichever matches what your server actually exposes. The native CAS protocol below is the right choice when only CAS is available (common in older Apereo / education / government deployments) or when you want the smallest integration surface.

L2M Manage supports CAS (Central Authentication Service) protocol versions 2.0 and 3.0. The login flow redirects the browser to `<cas-server-url>/login?service=<l2m-manage-callback>`; on success, L2M Manage exchanges the returned service ticket via the standard `/serviceValidate` endpoint and provisions the user from the XML response. The callback URL registered with the CAS server should point to `<server-url>/auth/cas/callback`.

CAS responses are parsed with or without the `cas:` XML namespace, so most servers in the wild work without extra tuning. CAS Single Sign-Out is wired into `/auth/logout` and sends the browser to `<cas-server-url>/logout?service=<server-external-url>` when the active session originated from CAS.

The following CLI flags are available for CAS configuration:

| <div style="width:200px">Flag</div>           | Description                                                                                                                                                                                |
|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `--cas-server-url`                            | CAS server base URL, e.g., `https://cas.example.com/cas`. Setting this enables CAS login and requires `--cas-callback-url` or `--server-external-url`.                                                                     |
| `--cas-callback-url` (Conditional)            | CAS callback URL registered with the CAS server. Required when CAS is enabled unless `--server-external-url` is set, in which case it defaults to `<server-external-url>/auth/cas/callback`.                               |
| `--cas-validate-endpoint` (Optional)          | CAS ticket validation endpoint, relative to `--cas-server-url`. Default: `/p3/serviceValidate` (CAS 3.0, returns user attributes). Use `/serviceValidate` only when targeting a pre-CAS-3.0 server. |
| `--cas-username-attribute` (Optional)         | CAS XML attribute name to use as the L2M Manage username. Defaults to the CAS `cas:user` element when unset.                                                                                 |
| `--cas-full-name-attribute` (Optional)        | CAS XML attribute name to use as the user's full name, e.g., `displayName`. Falls back to a `displayName` attribute if present, otherwise the username.                                    |
| `--cas-avatar-attribute` (Optional)           | CAS XML attribute name to use as the user's avatar URL.                                                                                                                                    |
| `--external-auth-provider-name` (Optional)    | Name of the identity provider shown on the login page's SSO button, e.g., `Campus SSO`. Defaults to `CAS` when unset.                                                                       |
| `--external-auth-default-inactive` (Optional) | Prevents new SSO users from being activated by default.                                                                                                                                    |

You can also set these options via environment variables instead of CLI flags:

```bash
L2M_MANAGE_CAS_SERVER_URL="https://cas.example.com/cas"
# Required: set either L2M_MANAGE_SERVER_EXTERNAL_URL or L2M_MANAGE_CAS_CALLBACK_URL
L2M_MANAGE_SERVER_EXTERNAL_URL="https://l2m-manage.example.com"
# Optional
L2M_MANAGE_CAS_CALLBACK_URL="{your-server-url}/auth/cas/callback"
L2M_MANAGE_CAS_VALIDATE_ENDPOINT="/p3/serviceValidate"
L2M_MANAGE_CAS_USERNAME_ATTRIBUTE="uid"
L2M_MANAGE_CAS_FULL_NAME_ATTRIBUTE="displayName"
L2M_MANAGE_CAS_AVATAR_ATTRIBUTE=""
L2M_MANAGE_EXTERNAL_AUTH_PROVIDER_NAME="Campus SSO"
L2M_MANAGE_EXTERNAL_AUTH_DEFAULT_INACTIVE="true"
```

### Example: Integrate with an Apereo CAS server

1. Register L2M Manage as a service on the CAS server with `serviceId` matching `<your-server-url>/auth/cas/callback`. Allow the attributes you intend to map (e.g., `uid`, `displayName`).

2. Run L2M Manage with the CAS configuration. The following example uses Docker with CUDA:

```bash
sudo docker run -d --name l2m-manage \
    --restart=unless-stopped \
    --privileged \
    --network=host \
    --volume /var/run/docker.sock:/var/run/docker.sock \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    --runtime nvidia \
    -e L2M_MANAGE_SERVER_EXTERNAL_URL="https://l2m-manage.example.com" \
    -e L2M_MANAGE_CAS_SERVER_URL="https://cas.example.com/cas" \
    -e L2M_MANAGE_CAS_USERNAME_ATTRIBUTE="uid" \
    -e L2M_MANAGE_CAS_FULL_NAME_ATTRIBUTE="displayName" \
    l2m-manage/l2m-manage
```

!!! note

    If your CAS server uses a certificate issued by a private or corporate CA, see [Additional Trusted CAs](../installation/installation.md#additional-trusted-cas) for how to mount CA certificates into the L2M Manage container.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
