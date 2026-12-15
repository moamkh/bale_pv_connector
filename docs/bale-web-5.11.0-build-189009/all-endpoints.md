# All Bale Web RPC endpoints

619 unique RPCs from Bale Web 5.11.0 build 189009.

| RPC | Parameters | Client status | Details |
|---|---|---|---|
| `ai.bale.pushak.Push/RegisterGooglePush` | projectId, token | missing | [Open](services/ai-bale-pushak-Push.md#registergooglepush) |
| `ai.bale.pushak.Push/RegisterPush` | pushVersion | missing | [Open](services/ai-bale-pushak-Push.md#registerpush) |
| `ai.bale.pushak.Push/SetConfig` | unresolved | missing | [Open](services/ai-bale-pushak-Push.md#setconfig) |
| `ai.bale.pushak.Push/UnregisterAllPushCredentials` | empty | missing | [Open](services/ai-bale-pushak-Push.md#unregisterallpushcredentials) |
| `ai.bale.pushak.Push/UnregisterGooglePush` | token | missing | [Open](services/ai-bale-pushak-Push.md#unregistergooglepush) |
| `ai.bale.server.Files/FileUploadCancel` | file | missing | [Open](services/ai-bale-server-Files.md#fileuploadcancel) |
| `ai.bale.server.Files/GetFileHashes` | file, offset | missing | [Open](services/ai-bale-server-Files.md#getfilehashes) |
| `ai.bale.server.Files/GetNasimFilePublicUrl` | peer, file, filename | missing | [Open](services/ai-bale-server-Files.md#getnasimfilepublicurl) |
| `ai.bale.server.Files/GetNasimFileUploadResume` | file | missing | [Open](services/ai-bale-server-Files.md#getnasimfileuploadresume) |
| `ai.bale.server.Files/GetNasimFileUploadUrl` | expectedSize, crc, uid, name, mimeType, exPeer, sendType, chunkSize, compressedSize, fileKind, temporaryLifetimeDays | implemented | [Open](services/ai-bale-server-Files.md#getnasimfileuploadurl) |
| `ai.bale.server.Files/GetNasimFileUrl` | file, ciphertext | implemented | [Open](services/ai-bale-server-Files.md#getnasimfileurl) |
| `ai.bale.server.Files/GetNasimFileUrls` | files, ciphertext | implemented | [Open](services/ai-bale-server-Files.md#getnasimfileurls) |
| `ai.bale.server.Files/GetUploadLimits` | empty | missing | [Open](services/ai-bale-server-Files.md#getuploadlimits) |
| `bale.abacus.v1.Abacus/EnableShowReactionFlag` | empty | missing | [Open](services/bale-abacus-v1-Abacus.md#enableshowreactionflag) |
| `bale.abacus.v1.Abacus/GetMessageReactionsList` | peer, rid, date, code, page, limit | implemented | [Open](services/bale-abacus-v1-Abacus.md#getmessagereactionslist) |
| `bale.abacus.v1.Abacus/GetMessagesReactions` | peer, originPeer, source | missing | [Open](services/bale-abacus-v1-Abacus.md#getmessagesreactions) |
| `bale.abacus.v1.Abacus/GetMessagesViews` | peer, increment, source | missing | [Open](services/bale-abacus-v1-Abacus.md#getmessagesviews) |
| `bale.abacus.v1.Abacus/GetShowReactionFlag` | empty | missing | [Open](services/bale-abacus-v1-Abacus.md#getshowreactionflag) |
| `bale.abacus.v1.Abacus/LoadReactions` | peer, ignoreCountViews | missing | [Open](services/bale-abacus-v1-Abacus.md#loadreactions) |
| `bale.abacus.v1.Abacus/MessageReactionsRead` | peer, messageId | missing | [Open](services/bale-abacus-v1-Abacus.md#messagereactionsread) |
| `bale.abacus.v1.Abacus/MessageRemoveReaction` | peer, rid, code, date, source | implemented | [Open](services/bale-abacus-v1-Abacus.md#messageremovereaction) |
| `bale.abacus.v1.Abacus/MessageSetReaction` | peer, rid, code, date, source | implemented | [Open](services/bale-abacus-v1-Abacus.md#messagesetreaction) |
| `bale.advertisement.v1.Advertisement/AddCustomIncome` | type, amount, description, customerUserId, customerName, paymentMethod, paymentDate, depositTrackingId, adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#addcustomincome) |
| `bale.advertisement.v1.Advertisement/BuildAudienceQuery` | definition | missing | [Open](services/bale-advertisement-v1-Advertisement.md#buildaudiencequery) |
| `bale.advertisement.v1.Advertisement/CalculatePrice` | spot, viewCount, clickCount, link, isInstant, tag1, tag2, targeting | missing | [Open](services/bale-advertisement-v1-Advertisement.md#calculateprice) |
| `bale.advertisement.v1.Advertisement/ChangeAccountState` | state, ownerId, reason | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changeaccountstate) |
| `bale.advertisement.v1.Advertisement/ChangeAdState` | adId, state, reason | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changeadstate) |
| `bale.advertisement.v1.Advertisement/ChangeBonusCodeState` | code, state | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changebonuscodestate) |
| `bale.advertisement.v1.Advertisement/ChangeBusinessLicenseState` | ownerId, peerKey, licenseType, status, rejectionReason, expiresAt | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changebusinesslicensestate) |
| `bale.advertisement.v1.Advertisement/ChangeCampaignContentState` | campaignId, state, reason | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changecampaigncontentstate) |
| `bale.advertisement.v1.Advertisement/ChangeCampaignState` | campaignId, state, rejectionReason | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changecampaignstate) |
| `bale.advertisement.v1.Advertisement/ChangeChannelIncomeOwner` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changechannelincomeowner) |
| `bale.advertisement.v1.Advertisement/ChangeChannelShowAdPermissions` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changechannelshowadpermissions) |
| `bale.advertisement.v1.Advertisement/ChangeStatusDialogAdOrder` | id, targetStatus, date, rejectionReason | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changestatusdialogadorder) |
| `bale.advertisement.v1.Advertisement/ChangeUserDataState` | ownerId, state, reason | missing | [Open](services/bale-advertisement-v1-Advertisement.md#changeuserdatastate) |
| `bale.advertisement.v1.Advertisement/ChannelIncomeGetCredit` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#channelincomegetcredit) |
| `bale.advertisement.v1.Advertisement/ConvertIncome` | convertToPoints, convertToGiftPacket, convertToGiftPacketForChannelOwner | missing | [Open](services/bale-advertisement-v1-Advertisement.md#convertincome) |
| `bale.advertisement.v1.Advertisement/CreateAd` | adData, price, depositTrackingId, paymentMethod, paymentDate, isPinBanner | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createad) |
| `bale.advertisement.v1.Advertisement/CreateAndStartChannelAd` | title, description, link, platform, viewCount, clickCount, startTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createandstartchannelad) |
| `bale.advertisement.v1.Advertisement/CreateAutomatedAudience` | definition, randomGroups | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createautomatedaudience) |
| `bale.advertisement.v1.Advertisement/CreateBaleDialogCustomAd` | pic, title, description, link, platform | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createbaledialogcustomad) |
| `bale.advertisement.v1.Advertisement/CreateBonusCode` | data, autoGenerate | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createbonuscode) |
| `bale.advertisement.v1.Advertisement/CreateChannelIncomeFactor` | peerId, year, month | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createchannelincomefactor) |
| `bale.advertisement.v1.Advertisement/CreateCustomCampaignPackage` | userId, baseCredit, creditExpireDays, campaignDailyCapacity, allowedConcurrentCampaign, audienceId, campaignViewCoef, campaignClickCoef | missing | [Open](services/bale-advertisement-v1-Advertisement.md#createcustomcampaignpackage) |
| `bale.advertisement.v1.Advertisement/DeleteCustomIncome` | id | missing | [Open](services/bale-advertisement-v1-Advertisement.md#deletecustomincome) |
| `bale.advertisement.v1.Advertisement/EditAccount` | account, isRestoreExpiredCredit, depositTrackingId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#editaccount) |
| `bale.advertisement.v1.Advertisement/EditCampaignAd` | ad | missing | [Open](services/bale-advertisement-v1-Advertisement.md#editcampaignad) |
| `bale.advertisement.v1.Advertisement/EditCampaignContent` | campaign | missing | [Open](services/bale-advertisement-v1-Advertisement.md#editcampaigncontent) |
| `bale.advertisement.v1.Advertisement/EstimateChannelSponsoredIncome` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#estimatechannelsponsoredincome) |
| `bale.advertisement.v1.Advertisement/FinishAd` | id | missing | [Open](services/bale-advertisement-v1-Advertisement.md#finishad) |
| `bale.advertisement.v1.Advertisement/FinishAdV2` | adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#finishadv2) |
| `bale.advertisement.v1.Advertisement/FinishChannelAd` | id | missing | [Open](services/bale-advertisement-v1-Advertisement.md#finishchannelad) |
| `bale.advertisement.v1.Advertisement/GetAccountData` | ownerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getaccountdata) |
| `bale.advertisement.v1.Advertisement/GetAccounts` | pageData | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getaccounts) |
| `bale.advertisement.v1.Advertisement/GetAccountsByState` | state, pageData | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getaccountsbystate) |
| `bale.advertisement.v1.Advertisement/GetActiveAds` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getactiveads) |
| `bale.advertisement.v1.Advertisement/GetActiveChannelAds` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getactivechannelads) |
| `bale.advertisement.v1.Advertisement/GetAdData` | adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getaddata) |
| `bale.advertisement.v1.Advertisement/GetAdDetail` | title, from, to | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getaddetail) |
| `bale.advertisement.v1.Advertisement/GetAdProvider` | peerId, adType, adSpot, adCount, includeNonZeroPlacements | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getadprovider) |
| `bale.advertisement.v1.Advertisement/GetAdReport` | adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getadreport) |
| `bale.advertisement.v1.Advertisement/GetAdReportV2` | adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getadreportv2) |
| `bale.advertisement.v1.Advertisement/GetAdsBySpotAndPlatform` | spot, peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getadsbyspotandplatform) |
| `bale.advertisement.v1.Advertisement/GetAdsByStateAndSpot` | pagingData, state, spot | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getadsbystateandspot) |
| `bale.advertisement.v1.Advertisement/GetAllChannelIncomesFactor` | year, month | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getallchannelincomesfactor) |
| `bale.advertisement.v1.Advertisement/GetAllPaymentHistory` | startDate, endDate | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getallpaymenthistory) |
| `bale.advertisement.v1.Advertisement/GetAvailableCampaignStartDate` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getavailablecampaignstartdate) |
| `bale.advertisement.v1.Advertisement/GetAwaitingToShowAds` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getawaitingtoshowads) |
| `bale.advertisement.v1.Advertisement/GetAwaitingToShowChannelAds` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getawaitingtoshowchannelads) |
| `bale.advertisement.v1.Advertisement/GetBaleCustomAd` | adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getbalecustomad) |
| `bale.advertisement.v1.Advertisement/GetBonusCodeData` | code | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getbonuscodedata) |
| `bale.advertisement.v1.Advertisement/GetBonusCodes` | pageData | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getbonuscodes) |
| `bale.advertisement.v1.Advertisement/GetBusinessAds` | pagingData, state | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getbusinessads) |
| `bale.advertisement.v1.Advertisement/GetBusinessLicenses` | userId, status, pagingData | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getbusinesslicenses) |
| `bale.advertisement.v1.Advertisement/GetBusinessLicensesByPeer` | link, ownerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getbusinesslicensesbypeer) |
| `bale.advertisement.v1.Advertisement/GetCRMIssues` | unresolved | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcrmissues) |
| `bale.advertisement.v1.Advertisement/GetCampaignAds` | pagingData, state | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcampaignads) |
| `bale.advertisement.v1.Advertisement/GetCampaignContentById` | campaignId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcampaigncontentbyid) |
| `bale.advertisement.v1.Advertisement/GetCampaignContents` | pagingData, state | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcampaigncontents) |
| `bale.advertisement.v1.Advertisement/GetCampaignData` | campaignId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcampaigndata) |
| `bale.advertisement.v1.Advertisement/GetChannelAds` | groupId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelads) |
| `bale.advertisement.v1.Advertisement/GetChannelEarnMoneyInfo` | groupId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelearnmoneyinfo) |
| `bale.advertisement.v1.Advertisement/GetChannelEarnMoneyStatus` | groupId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelearnmoneystatus) |
| `bale.advertisement.v1.Advertisement/GetChannelGraphReport` | peerId, startTime, endTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelgraphreport) |
| `bale.advertisement.v1.Advertisement/GetChannelIncomeReport` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelincomereport) |
| `bale.advertisement.v1.Advertisement/GetChannelOwnerBankInformation` | channelId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelownerbankinformation) |
| `bale.advertisement.v1.Advertisement/GetChannelShowAdCategoryFilter` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelshowadcategoryfilter) |
| `bale.advertisement.v1.Advertisement/GetChannelShowAdPermissions` | peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelshowadpermissions) |
| `bale.advertisement.v1.Advertisement/GetChannelSponsoredIncomeReport` | peerId, startTime, endTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelsponsoredincomereport) |
| `bale.advertisement.v1.Advertisement/GetChannelUndepositedIncomes` | year, month | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelundepositedincomes) |
| `bale.advertisement.v1.Advertisement/GetChannelsViewReport` | startTime, endTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getchannelsviewreport) |
| `bale.advertisement.v1.Advertisement/GetConfig` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getconfig) |
| `bale.advertisement.v1.Advertisement/GetCreditHistory` | ownerId, startTime, endTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcredithistory) |
| `bale.advertisement.v1.Advertisement/GetCreditableAccounts` | pageData | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcreditableaccounts) |
| `bale.advertisement.v1.Advertisement/GetCustomIncomes` | startTime, endTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getcustomincomes) |
| `bale.advertisement.v1.Advertisement/GetDialogAdOrderDetails` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getdialogadorderdetails) |
| `bale.advertisement.v1.Advertisement/GetDialogAdOrderPaymentToken` | id, rialAmount, coinAmount | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getdialogadorderpaymenttoken) |
| `bale.advertisement.v1.Advertisement/GetFactorEligibleAds` | tBegin, tEnd | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getfactoreligibleads) |
| `bale.advertisement.v1.Advertisement/GetInvoiceContent` | invoiceRequestId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getinvoicecontent) |
| `bale.advertisement.v1.Advertisement/GetLegalOrgChannels` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getlegalorgchannels) |
| `bale.advertisement.v1.Advertisement/GetMyContactPopularChannels` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getmycontactpopularchannels) |
| `bale.advertisement.v1.Advertisement/GetOnBoardingChannels` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getonboardingchannels) |
| `bale.advertisement.v1.Advertisement/GetOnboardingPeers` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getonboardingpeers) |
| `bale.advertisement.v1.Advertisement/GetOnboardingPosts` | categoryId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getonboardingposts) |
| `bale.advertisement.v1.Advertisement/GetOnboardingSpotData` | onboardingSpot, suggestedPeerType | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getonboardingspotdata) |
| `bale.advertisement.v1.Advertisement/GetPaidAdsByTime` | pagingData, startTime, endTime | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getpaidadsbytime) |
| `bale.advertisement.v1.Advertisement/GetPaymentData` | adId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getpaymentdata) |
| `bale.advertisement.v1.Advertisement/GetPendingBusinessLicenses` | pagingData | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getpendingbusinesslicenses) |
| `bale.advertisement.v1.Advertisement/GetPeriodCapacityData` | beginDate, endDate | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getperiodcapacitydata) |
| `bale.advertisement.v1.Advertisement/GetUserAds` | pagingData, userId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getuserads) |
| `bale.advertisement.v1.Advertisement/GetUserAuthData` | channelId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getuserauthdata) |
| `bale.advertisement.v1.Advertisement/GetUserCampaigns` | pagingData, userId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getusercampaigns) |
| `bale.advertisement.v1.Advertisement/GetUserOnboardingScenario` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getuseronboardingscenario) |
| `bale.advertisement.v1.Advertisement/GetUserStatus` | userId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getuserstatus) |
| `bale.advertisement.v1.Advertisement/GetVODContents` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#getvodcontents) |
| `bale.advertisement.v1.Advertisement/MergeCustomIncomeRecords` | unresolved | missing | [Open](services/bale-advertisement-v1-Advertisement.md#mergecustomincomerecords) |
| `bale.advertisement.v1.Advertisement/MergeIncreaseCreditRecords` | unresolved | missing | [Open](services/bale-advertisement-v1-Advertisement.md#mergeincreasecreditrecords) |
| `bale.advertisement.v1.Advertisement/ModifyCapacity` | date, val | missing | [Open](services/bale-advertisement-v1-Advertisement.md#modifycapacity) |
| `bale.advertisement.v1.Advertisement/RegisterForEarnMoney` | info | missing | [Open](services/bale-advertisement-v1-Advertisement.md#registerforearnmoney) |
| `bale.advertisement.v1.Advertisement/RetryFailedAutoSentInvoice` | failedInvoiceRequestId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#retryfailedautosentinvoice) |
| `bale.advertisement.v1.Advertisement/SendAdminMessage` | receiver, messageText, fileId, fileName | missing | [Open](services/bale-advertisement-v1-Advertisement.md#sendadminmessage) |
| `bale.advertisement.v1.Advertisement/SendFactorMessage` | channelId, messageText, fileId, fileName, year, month | missing | [Open](services/bale-advertisement-v1-Advertisement.md#sendfactormessage) |
| `bale.advertisement.v1.Advertisement/SendInvoiceForPaymentHistoryRecord` | recordId, depositTrackingId, paymentHistoryType | missing | [Open](services/bale-advertisement-v1-Advertisement.md#sendinvoiceforpaymenthistoryrecord) |
| `bale.advertisement.v1.Advertisement/SendLegalOrgChannelIncome` | channelId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#sendlegalorgchannelincome) |
| `bale.advertisement.v1.Advertisement/SetAdTarget` | adId, targeting | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setadtarget) |
| `bale.advertisement.v1.Advertisement/SetCapacityMaxViews` | data, spot | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setcapacitymaxviews) |
| `bale.advertisement.v1.Advertisement/SetChannelIncomeSharePercent` | peerId, percent | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setchannelincomesharepercent) |
| `bale.advertisement.v1.Advertisement/SetChannelInvoiceInfo` | peerId, nationalCode, address, postalCode, name, tag1, tag2, birthDate | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setchannelinvoiceinfo) |
| `bale.advertisement.v1.Advertisement/SetChannelOwnerBankInformation` | channelId, nationalCode, birthDate, address, postalCode, melliAccountNumber | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setchannelownerbankinformation) |
| `bale.advertisement.v1.Advertisement/SetOnBoardingChannels` | channels | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setonboardingchannels) |
| `bale.advertisement.v1.Advertisement/SetUserAuthData` | channelId, nationalCode, birthDate, address, postalCode, melliAccountNumber | missing | [Open](services/bale-advertisement-v1-Advertisement.md#setuserauthdata) |
| `bale.advertisement.v1.Advertisement/StartAd` | adId, startTime, platform, autoFinish | missing | [Open](services/bale-advertisement-v1-Advertisement.md#startad) |
| `bale.advertisement.v1.Advertisement/StartBaleCustomAd` | id, platform, pic, title, description, link, startTime, viewCount, clickCount | missing | [Open](services/bale-advertisement-v1-Advertisement.md#startbalecustomad) |
| `bale.advertisement.v1.Advertisement/StartChannelAdFromOrder` | id, title, description, link, startTime, viewCount, clickCount, platform | missing | [Open](services/bale-advertisement-v1-Advertisement.md#startchanneladfromorder) |
| `bale.advertisement.v1.Advertisement/StartFromOrder` | id, platform, pic, title, description, link, startTime, viewCount, clickCount | missing | [Open](services/bale-advertisement-v1-Advertisement.md#startfromorder) |
| `bale.advertisement.v1.Advertisement/StopAllBaleCustomAds` | empty | missing | [Open](services/bale-advertisement-v1-Advertisement.md#stopallbalecustomads) |
| `bale.advertisement.v1.Advertisement/SubmitChannelAdOrder` | order | missing | [Open](services/bale-advertisement-v1-Advertisement.md#submitchanneladorder) |
| `bale.advertisement.v1.Advertisement/SubmitDialogAdOrder` | dialogAdOrder | missing | [Open](services/bale-advertisement-v1-Advertisement.md#submitdialogadorder) |
| `bale.advertisement.v1.Advertisement/SubmitPhotoForBaleCustomAd` | adId, pic | missing | [Open](services/bale-advertisement-v1-Advertisement.md#submitphotoforbalecustomad) |
| `bale.advertisement.v1.Advertisement/UpdateBusinessAd` | updatedAd | missing | [Open](services/bale-advertisement-v1-Advertisement.md#updatebusinessad) |
| `bale.advertisement.v1.Advertisement/UpdateCRMIssue` | unresolved | missing | [Open](services/bale-advertisement-v1-Advertisement.md#updatecrmissue) |
| `bale.advertisement.v1.Advertisement/UpdateClick` | id, count, peer | missing | [Open](services/bale-advertisement-v1-Advertisement.md#updateclick) |
| `bale.advertisement.v1.Advertisement/UpdateGroupStatus` | groupId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#updategroupstatus) |
| `bale.advertisement.v1.Advertisement/UpdateView` | id, count, peerId | missing | [Open](services/bale-advertisement-v1-Advertisement.md#updateview) |
| `bale.advertisement.v1.Advertisement/UploadFile` | content, fileType, filename | missing | [Open](services/bale-advertisement-v1-Advertisement.md#uploadfile) |
| `bale.appzar.v1.Appzar/GetMenuButton` | botUserId | missing | [Open](services/bale-appzar-v1-Appzar.md#getmenubutton) |
| `bale.appzar.v1.Appzar/GetMiniAppUrl` | botUserId, screenMode, themeParams, main, menuButton, keyboardButton, directLink | missing | [Open](services/bale-appzar-v1-Appzar.md#getminiappurl) |
| `bale.appzar.v1.Appzar/InvokeCustomMethod` | botUserId, method, params | missing | [Open](services/bale-appzar-v1-Appzar.md#invokecustommethod) |
| `bale.auth.v1.Auth/ChangeLanguage` | language | missing | [Open](services/bale-auth-v1-Auth.md#changelanguage) |
| `bale.auth.v1.Auth/ChangePhone` | phoneNumber, code, transactionHash | missing | [Open](services/bale-auth-v1-Auth.md#changephone) |
| `bale.auth.v1.Auth/DeleteAccount` | code, transactionHash | missing | [Open](services/bale-auth-v1-Auth.md#deleteaccount) |
| `bale.auth.v1.Auth/EnableTwoFactorAuthentication` | email, password | missing | [Open](services/bale-auth-v1-Auth.md#enabletwofactorauthentication) |
| `bale.auth.v1.Auth/GetAuthSessions` | empty | missing | [Open](services/bale-auth-v1-Auth.md#getauthsessions) |
| `bale.auth.v1.Auth/GetBajeBamTicket` | expDateTime, mobileNo | missing | [Open](services/bale-auth-v1-Auth.md#getbajebamticket) |
| `bale.auth.v1.Auth/GetBaleTicket` | expDateTime, mobileNo, clientId | missing | [Open](services/bale-auth-v1-Auth.md#getbaleticket) |
| `bale.auth.v1.Auth/GetJWTToken` | empty | missing | [Open](services/bale-auth-v1-Auth.md#getjwttoken) |
| `bale.auth.v1.Auth/GetTicket` | jsonRequest, jsonSign | missing | [Open](services/bale-auth-v1-Auth.md#getticket) |
| `bale.auth.v1.Auth/GetUserIdToken` | ticket | missing | [Open](services/bale-auth-v1-Auth.md#getuseridtoken) |
| `bale.auth.v1.Auth/IsTwoFactorAuthenticationEnabled` | empty | missing | [Open](services/bale-auth-v1-Auth.md#istwofactorauthenticationenabled) |
| `bale.auth.v1.Auth/RecoverPassword` | transactionHash | missing | [Open](services/bale-auth-v1-Auth.md#recoverpassword) |
| `bale.auth.v1.Auth/SendChangePhoneVerificationCode` | empty | missing | [Open](services/bale-auth-v1-Auth.md#sendchangephoneverificationcode) |
| `bale.auth.v1.Auth/SendDeleteAccountVerificationCode` | empty | missing | [Open](services/bale-auth-v1-Auth.md#senddeleteaccountverificationcode) |
| `bale.auth.v1.Auth/SetNewPassword` | newPassword, transactionHash | missing | [Open](services/bale-auth-v1-Auth.md#setnewpassword) |
| `bale.auth.v1.Auth/SignOut` | empty | missing | [Open](services/bale-auth-v1-Auth.md#signout) |
| `bale.auth.v1.Auth/SignUp` | transactionHash, name, sex, password, language | missing | [Open](services/bale-auth-v1-Auth.md#signup) |
| `bale.auth.v1.Auth/StartPhoneAuth` | phoneNumber, appId, apiKey, deviceHash, deviceTitle, timeZone, preferredLanguages, imeiList, sendCodeType | implemented | [Open](services/bale-auth-v1-Auth.md#startphoneauth) |
| `bale.auth.v1.Auth/TerminateAllSessions` | empty | missing | [Open](services/bale-auth-v1-Auth.md#terminateallsessions) |
| `bale.auth.v1.Auth/TerminateSession` | id | missing | [Open](services/bale-auth-v1-Auth.md#terminatesession) |
| `bale.auth.v1.Auth/ValidateCode` | transactionHash, code, isJwt, futureAuthTokens, language | implemented | [Open](services/bale-auth-v1-Auth.md#validatecode) |
| `bale.auth.v1.Auth/ValidatePassword` | transactionHash, password, isJwt, language | missing | [Open](services/bale-auth-v1-Auth.md#validatepassword) |
| `bale.auth.v1.Auth/VerifyEmail` | email, code | missing | [Open](services/bale-auth-v1-Auth.md#verifyemail) |
| `bale.auth.v1.Auth/VerifyPassword` | password | missing | [Open](services/bale-auth-v1-Auth.md#verifypassword) |
| `bale.auth.v1.Auth/VerifyPasswordRecovery` | code, transactionHash | missing | [Open](services/bale-auth-v1-Auth.md#verifypasswordrecovery) |
| `bale.balebank.v1.GoldGiftPacket/GetWinnerIDs` | giftPacketId | missing | [Open](services/bale-balebank-v1-GoldGiftPacket.md#getwinnerids) |
| `bale.balebank.v1.GoldGiftPacket/OpenGoldGiftPacket` | giftPacketId | missing | [Open](services/bale-balebank-v1-GoldGiftPacket.md#opengoldgiftpacket) |
| `bale.balebank.v1.GoldGiftPacket/SendGoldGiftPacket` | amount, count, description, givingType, randomId, peer | missing | [Open](services/bale-balebank-v1-GoldGiftPacket.md#sendgoldgiftpacket) |
| `bale.balebank.v1.GoldWallet/GetBalance` | empty | missing | [Open](services/bale-balebank-v1-GoldWallet.md#getbalance) |
| `bale.balebank.v1.GoldWallet/GetFixIncomeBalance` | empty | missing | [Open](services/bale-balebank-v1-GoldWallet.md#getfixincomebalance) |
| `bale.bank.v1.Bank/BuyFastCharge` | amount, phoneNumber, operator, chargeType | missing | [Open](services/bale-bank-v1-Bank.md#buyfastcharge) |
| `bale.bank.v1.Bank/GetCardRemain` | cardNumber, cvv2, expireDate, pin2 | missing | [Open](services/bale-bank-v1-Bank.md#getcardremain) |
| `bale.bank.v1.Bank/GetCardTransferToken` | peerUserId, msgRid, description | missing | [Open](services/bale-bank-v1-Bank.md#getcardtransfertoken) |
| `bale.bank.v1.Bank/GetOTPToken` | cardNumberStartingSix | missing | [Open](services/bale-bank-v1-Bank.md#getotptoken) |
| `bale.bank.v1.Bank/GetOTPTokenV2` | messagePeer, msgRid, msgDate, peerUserId, cardNumberStartingSix | missing | [Open](services/bale-bank-v1-Bank.md#getotptokenv2) |
| `bale.bank.v1.Bank/GetOrganizationPaymentToken` | organizationId, invoiceId, amount | missing | [Open](services/bale-bank-v1-Bank.md#getorganizationpaymenttoken) |
| `bale.bank.v1.Bank/GetPSProxyPaymentToken` | paymentAmount, msg, description | missing | [Open](services/bale-bank-v1-Bank.md#getpsproxypaymenttoken) |
| `bale.bank.v1.Bank/GetPSProxyToken` | empty | missing | [Open](services/bale-bank-v1-Bank.md#getpsproxytoken) |
| `bale.bank.v1.Bank/GetPayMoneyRequestToken` | messagePeer, msgRid, msgDate, recipient, description | missing | [Open](services/bale-bank-v1-Bank.md#getpaymoneyrequesttoken) |
| `bale.bank.v1.Bank/GetPaymentToken` | msg, description, amount | missing | [Open](services/bale-bank-v1-Bank.md#getpaymenttoken) |
| `bale.bank.v1.Bank/GetPayvandCardList` | empty | missing | [Open](services/bale-bank-v1-Bank.md#getpayvandcardlist) |
| `bale.bank.v1.Bank/GetRecentCharges` | empty | missing | [Open](services/bale-bank-v1-Bank.md#getrecentcharges) |
| `bale.bank.v1.Bank/GetRemainToken` | cardNumberStartingSix | missing | [Open](services/bale-bank-v1-Bank.md#getremaintoken) |
| `bale.bank.v1.Bank/GetSadadPSPPaymentToken` | msg, paymentAmount, description | missing | [Open](services/bale-bank-v1-Bank.md#getsadadpsppaymenttoken) |
| `bale.bank.v1.Bank/GetTokenInvoice` | service | missing | [Open](services/bale-bank-v1-Bank.md#gettokeninvoice) |
| `bale.bank.v1.Bank/GrantBankiAccess` | bot, serviceKey | missing | [Open](services/bale-bank-v1-Bank.md#grantbankiaccess) |
| `bale.charnet.v1.CharnetService/BuyCharge` | walletToken, phoneNumber, amount, operatorType, remaining, chargeType, targetUserId, voucherId | missing | [Open](services/bale-charnet-v1-CharnetService.md#buycharge) |
| `bale.charnet.v1.CharnetService/BuyInternetBundle` | walletToken, phoneNumber, bundleId, operatorType, remaining, targetUserId | missing | [Open](services/bale-charnet-v1-CharnetService.md#buyinternetbundle) |
| `bale.charnet.v1.CharnetService/DeleteRecentChargeOrder` | accessHash | missing | [Open](services/bale-charnet-v1-CharnetService.md#deleterecentchargeorder) |
| `bale.charnet.v1.CharnetService/DeleteRecentInternetBundleOrder` | orderId | missing | [Open](services/bale-charnet-v1-CharnetService.md#deleterecentinternetbundleorder) |
| `bale.charnet.v1.CharnetService/GetInternetBundleList` | operatorType, simCardType, phoneNumber | missing | [Open](services/bale-charnet-v1-CharnetService.md#getinternetbundlelist) |
| `bale.charnet.v1.CharnetService/GetInternetBundlePaymentToken` | operatorType, bundleId, phoneNumber, targetUserId | missing | [Open](services/bale-charnet-v1-CharnetService.md#getinternetbundlepaymenttoken) |
| `bale.charnet.v1.CharnetService/GetRecentChargeOrders` | count | missing | [Open](services/bale-charnet-v1-CharnetService.md#getrecentchargeorders) |
| `bale.charnet.v1.CharnetService/GetRecentInternetBundleOrders` | count | missing | [Open](services/bale-charnet-v1-CharnetService.md#getrecentinternetbundleorders) |
| `bale.charnet.v1.CharnetService/GetTopUpChargePaymentToken` | providerCode, topupType, amount, targetPhoneNumber, targetUserId | missing | [Open](services/bale-charnet-v1-CharnetService.md#gettopupchargepaymenttoken) |
| `bale.charnet.v1.CharnetService/GetVoucherChargePaymentToken` | providerCode, amount, targetUserId | missing | [Open](services/bale-charnet-v1-CharnetService.md#getvoucherchargepaymenttoken) |
| `bale.crowdfunding.v1.CrowdFunding/GetParticipants` | messageId, limit, offset | missing | [Open](services/bale-crowdfunding-v1-CrowdFunding.md#getparticipants) |
| `bale.crowdfunding.v1.CrowdFunding/GetTotalPaidAmount` | messageId | missing | [Open](services/bale-crowdfunding-v1-CrowdFunding.md#gettotalpaidamount) |
| `bale.fanoos.v1.fanoos/Send` | eventName, items, date | missing | [Open](services/bale-fanoos-v1-fanoos.md#send) |
| `bale.fanoos.v1.fanoos/SendBatch` | unresolved | missing | [Open](services/bale-fanoos-v1-fanoos.md#sendbatch) |
| `bale.garson.v1.Garson/EditCustomServices` | unresolved | missing | [Open](services/bale-garson-v1-Garson.md#editcustomservices) |
| `bale.garson.v1.Garson/GetAdvertisementBot` | empty | missing | [Open](services/bale-garson-v1-Garson.md#getadvertisementbot) |
| `bale.garson.v1.Garson/GetBotBanners` | empty | missing | [Open](services/bale-garson-v1-Garson.md#getbotbanners) |
| `bale.garson.v1.Garson/GetBotsByCategory` | categoryId, pagination | missing | [Open](services/bale-garson-v1-Garson.md#getbotsbycategory) |
| `bale.garson.v1.Garson/GetCategorizedBots` | empty | missing | [Open](services/bale-garson-v1-Garson.md#getcategorizedbots) |
| `bale.garson.v1.Garson/GetCustomServices` | empty | missing | [Open](services/bale-garson-v1-Garson.md#getcustomservices) |
| `bale.garson.v1.Garson/GetRecommendedBots` | botId, pagination | missing | [Open](services/bale-garson-v1-Garson.md#getrecommendedbots) |
| `bale.garson.v1.Garson/GetRecommendedServices` | empty | missing | [Open](services/bale-garson-v1-Garson.md#getrecommendedservices) |
| `bale.garson.v1.Garson/GetServices` | version | missing | [Open](services/bale-garson-v1-Garson.md#getservices) |
| `bale.garson.v1.Garson/GetTrendBots` | empty | missing | [Open](services/bale-garson-v1-Garson.md#gettrendbots) |
| `bale.garson.v1.Garson/GetUserRepeatedBots` | empty | missing | [Open](services/bale-garson-v1-Garson.md#getuserrepeatedbots) |
| `bale.garson.v1.Garson/SearchServices` | query, language, source | missing | [Open](services/bale-garson-v1-Garson.md#searchservices) |
| `bale.ghasedak.v1.GhasedakService/GetDiff` | noRecoverMissingGroups | missing | [Open](services/bale-ghasedak-v1-GhasedakService.md#getdiff) |
| `bale.ghasedak.v1.GhasedakService/GetRoutesStates` | groupPeers | missing | [Open](services/bale-ghasedak-v1-GhasedakService.md#getroutesstates) |
| `bale.giftpacket.v1.GiftPacket/OpenGiftPacket` | msgIdentifier, receiverWalletId, pageNo, orderType | missing | [Open](services/bale-giftpacket-v1-GiftPacket.md#opengiftpacket) |
| `bale.giftpacket.v1.GiftPacket/SendGiftPacketWithWallet` | peer, randomId, message, sourceWalletId | missing | [Open](services/bale-giftpacket-v1-GiftPacket.md#sendgiftpacketwithwallet) |
| `bale.groups.v1.Groups/AddDiscussionGroupAdmin` | channel, discussionGroup | missing | [Open](services/bale-groups-v1-Groups.md#adddiscussiongroupadmin) |
| `bale.groups.v1.Groups/CreateGroup` | rid, title, groupType, nick, restriction | missing | [Open](services/bale-groups-v1-Groups.md#creategroup) |
| `bale.groups.v1.Groups/CreateGroupWelcomeMessage` | groupId, rid, message | missing | [Open](services/bale-groups-v1-Groups.md#creategroupwelcomemessage) |
| `bale.groups.v1.Groups/DeleteGroupWelcomeMessage` | groupId, rid | missing | [Open](services/bale-groups-v1-Groups.md#deletegroupwelcomemessage) |
| `bale.groups.v1.Groups/EditChannelNick` | groupPeer, nick, randomId | missing | [Open](services/bale-groups-v1-Groups.md#editchannelnick) |
| `bale.groups.v1.Groups/EditGroupAbout` | groupPeer, rid, about | missing | [Open](services/bale-groups-v1-Groups.md#editgroupabout) |
| `bale.groups.v1.Groups/EditGroupAvatar` | groupPeer, fileLocation, rid | missing | [Open](services/bale-groups-v1-Groups.md#editgroupavatar) |
| `bale.groups.v1.Groups/EditGroupDefaultCardNumber` | groupPeer, cardNumber | missing | [Open](services/bale-groups-v1-Groups.md#editgroupdefaultcardnumber) |
| `bale.groups.v1.Groups/EditGroupWelcomeMessage` | groupId, rid, message | missing | [Open](services/bale-groups-v1-Groups.md#editgroupwelcomemessage) |
| `bale.groups.v1.Groups/FetchGroupAdmins` | groupOutPeer | missing | [Open](services/bale-groups-v1-Groups.md#fetchgroupadmins) |
| `bale.groups.v1.Groups/GetBannedUsers` | group | missing | [Open](services/bale-groups-v1-Groups.md#getbannedusers) |
| `bale.groups.v1.Groups/GetCanSeeMessages` | groupPeer, userId | missing | [Open](services/bale-groups-v1-Groups.md#getcanseemessages) |
| `bale.groups.v1.Groups/GetFullGroup` | peer | implemented | [Open](services/bale-groups-v1-Groups.md#getfullgroup) |
| `bale.groups.v1.Groups/GetGroupDefaultCardNumber` | groupPeerr | missing | [Open](services/bale-groups-v1-Groups.md#getgroupdefaultcardnumber) |
| `bale.groups.v1.Groups/GetGroupInviteURL` | groupPeer | missing | [Open](services/bale-groups-v1-Groups.md#getgroupinviteurl) |
| `bale.groups.v1.Groups/GetGroupMembersCount` | group | missing | [Open](services/bale-groups-v1-Groups.md#getgroupmemberscount) |
| `bale.groups.v1.Groups/GetGroupPreview` | token, isOpenedOutsideBale | missing | [Open](services/bale-groups-v1-Groups.md#getgrouppreview) |
| `bale.groups.v1.Groups/GetGroupRecommendations` | source | missing | [Open](services/bale-groups-v1-Groups.md#getgrouprecommendations) |
| `bale.groups.v1.Groups/GetGroupWelcomeMessages` | groupId | missing | [Open](services/bale-groups-v1-Groups.md#getgroupwelcomemessages) |
| `bale.groups.v1.Groups/GetMemberPermissions` | group, user | missing | [Open](services/bale-groups-v1-Groups.md#getmemberpermissions) |
| `bale.groups.v1.Groups/GetMutualGroups` | peer | missing | [Open](services/bale-groups-v1-Groups.md#getmutualgroups) |
| `bale.groups.v1.Groups/GetMyGroups` | mode, isOwner | missing | [Open](services/bale-groups-v1-Groups.md#getmygroups) |
| `bale.groups.v1.Groups/GetPins` | groupPeer, page, limit | missing | [Open](services/bale-groups-v1-Groups.md#getpins) |
| `bale.groups.v1.Groups/InviteUser` | groupPeer, user, rid, messageCount | missing | [Open](services/bale-groups-v1-Groups.md#inviteuser) |
| `bale.groups.v1.Groups/InviteUsers` | groupPeer, rid | missing | [Open](services/bale-groups-v1-Groups.md#inviteusers) |
| `bale.groups.v1.Groups/JoinGroup` | token | missing | [Open](services/bale-groups-v1-Groups.md#joingroup) |
| `bale.groups.v1.Groups/JoinPublicGroup` | peer | missing | [Open](services/bale-groups-v1-Groups.md#joinpublicgroup) |
| `bale.groups.v1.Groups/KickUser` | groupPeer, user, rid | missing | [Open](services/bale-groups-v1-Groups.md#kickuser) |
| `bale.groups.v1.Groups/LeaveGroup` | groupPeer, rid, makeOrphan | missing | [Open](services/bale-groups-v1-Groups.md#leavegroup) |
| `bale.groups.v1.Groups/LoadFullGroups` | groups | missing | [Open](services/bale-groups-v1-Groups.md#loadfullgroups) |
| `bale.groups.v1.Groups/LoadGroupAvatars` | peer | missing | [Open](services/bale-groups-v1-Groups.md#loadgroupavatars) |
| `bale.groups.v1.Groups/LoadGroups` | peers | implemented | [Open](services/bale-groups-v1-Groups.md#loadgroups) |
| `bale.groups.v1.Groups/LoadMembers` | group, limit, next, condition, fillPresence | missing | [Open](services/bale-groups-v1-Groups.md#loadmembers) |
| `bale.groups.v1.Groups/MakeUserAdmin` | groupPeer, userPeer, adminTitle | missing | [Open](services/bale-groups-v1-Groups.md#makeuseradmin) |
| `bale.groups.v1.Groups/PinMessage` | senderUserId, groupPeer, date, msgRid | missing | [Open](services/bale-groups-v1-Groups.md#pinmessage) |
| `bale.groups.v1.Groups/RemoveDiscussionGroup` | rid, channel | missing | [Open](services/bale-groups-v1-Groups.md#removediscussiongroup) |
| `bale.groups.v1.Groups/RemoveGroupAvatar` | groupPeer, rid, avaterId | missing | [Open](services/bale-groups-v1-Groups.md#removegroupavatar) |
| `bale.groups.v1.Groups/RemovePin` | groupPeer | missing | [Open](services/bale-groups-v1-Groups.md#removepin) |
| `bale.groups.v1.Groups/RemoveSinglePin` | groupPeer, msgRid, msgDate | missing | [Open](services/bale-groups-v1-Groups.md#removesinglepin) |
| `bale.groups.v1.Groups/RemoveUserAdmin` | groupPeer, userPeer | missing | [Open](services/bale-groups-v1-Groups.md#removeuseradmin) |
| `bale.groups.v1.Groups/RevokeInviteURL` | groupPeer | missing | [Open](services/bale-groups-v1-Groups.md#revokeinviteurl) |
| `bale.groups.v1.Groups/SetAvailableReactions` | group, codes | missing | [Open](services/bale-groups-v1-Groups.md#setavailablereactions) |
| `bale.groups.v1.Groups/SetCanSeeHistory` | groupPeer, canSeeHistory | missing | [Open](services/bale-groups-v1-Groups.md#setcanseehistory) |
| `bale.groups.v1.Groups/SetCanSeeMessages` | groupPeer, userId, canSeeMessages | missing | [Open](services/bale-groups-v1-Groups.md#setcanseemessages) |
| `bale.groups.v1.Groups/SetDiscussionGroup` | rid, channel | missing | [Open](services/bale-groups-v1-Groups.md#setdiscussiongroup) |
| `bale.groups.v1.Groups/SetGroupDefaultPermissions` | group, permissions | missing | [Open](services/bale-groups-v1-Groups.md#setgroupdefaultpermissions) |
| `bale.groups.v1.Groups/SetMemberCustomTitle` | groupId, memberId, title | missing | [Open](services/bale-groups-v1-Groups.md#setmembercustomtitle) |
| `bale.groups.v1.Groups/SetMemberPermissions` | group, user, permissions | missing | [Open](services/bale-groups-v1-Groups.md#setmemberpermissions) |
| `bale.groups.v1.Groups/SetMessageCategories` | channelId, isEnabled | missing | [Open](services/bale-groups-v1-Groups.md#setmessagecategories) |
| `bale.groups.v1.Groups/SetRestriction` | groupOutPeer, restriction, nick | missing | [Open](services/bale-groups-v1-Groups.md#setrestriction) |
| `bale.groups.v1.Groups/SetSignMessages` | groupPeer, signMessages | missing | [Open](services/bale-groups-v1-Groups.md#setsignmessages) |
| `bale.groups.v1.Groups/SetSlowMode` | group, seconds | missing | [Open](services/bale-groups-v1-Groups.md#setslowmode) |
| `bale.groups.v1.Groups/SetTopics` | groupId, topicsEnabled, topicsView | missing | [Open](services/bale-groups-v1-Groups.md#settopics) |
| `bale.groups.v1.Groups/TransferOwnership` | groupPeer, newOwner | missing | [Open](services/bale-groups-v1-Groups.md#transferownership) |
| `bale.ketf.v1.Ketf/GetBotGroupPermissions` | botUserId, groupId | missing | [Open](services/bale-ketf-v1-Ketf.md#getbotgrouppermissions) |
| `bale.ketf.v1.Ketf/GetBotInfo` | botUserId | missing | [Open](services/bale-ketf-v1-Ketf.md#getbotinfo) |
| `bale.ketf.v1.Ketf/GetBotWhiteList` | botUserId | missing | [Open](services/bale-ketf-v1-Ketf.md#getbotwhitelist) |
| `bale.ketf.v1.Ketf/GetBots` | pagination | missing | [Open](services/bale-ketf-v1-Ketf.md#getbots) |
| `bale.ketf.v1.Ketf/GetInlineBotResults` | query, peer, botUserId, offset | missing | [Open](services/bale-ketf-v1-Ketf.md#getinlinebotresults) |
| `bale.ketf.v1.Ketf/GetPaymentDetails` | purchaseMessageId, invoiceIdentifier | missing | [Open](services/bale-ketf-v1-Ketf.md#getpaymentdetails) |
| `bale.ketf.v1.Ketf/GetUserContext` | botUserId | missing | [Open](services/bale-ketf-v1-Ketf.md#getusercontext) |
| `bale.ketf.v1.Ketf/GetWebappHash` | botUserId, data | missing | [Open](services/bale-ketf-v1-Ketf.md#getwebapphash) |
| `bale.ketf.v1.Ketf/InvokeCustomAction` | id, messageId, peer, openDialogAction, done | missing | [Open](services/bale-ketf-v1-Ketf.md#invokecustomaction) |
| `bale.ketf.v1.Ketf/SendAuthenticatedInlineCallBackData` | templateMessageId, data | missing | [Open](services/bale-ketf-v1-Ketf.md#sendauthenticatedinlinecallbackdata) |
| `bale.ketf.v1.Ketf/SendInlineCallBackData` | historyMessageIdentifier, data | missing | [Open](services/bale-ketf-v1-Ketf.md#sendinlinecallbackdata) |
| `bale.ketf.v1.Ketf/SendInlineCallback` | peer, messageId, data | missing | [Open](services/bale-ketf-v1-Ketf.md#sendinlinecallback) |
| `bale.ketf.v1.Ketf/SendMiniAppData` | botUserId, queryId, data, buttonText | missing | [Open](services/bale-ketf-v1-Ketf.md#sendminiappdata) |
| `bale.kifpool.v1.Kifpool/CashOut` | requestId, token, amount, account, pan, iban | missing | [Open](services/bale-kifpool-v1-Kifpool.md#cashout) |
| `bale.kifpool.v1.Kifpool/Charge` | paymentToken, referenceNo | missing | [Open](services/bale-kifpool-v1-Kifpool.md#charge) |
| `bale.kifpool.v1.Kifpool/CheckChargePermission` | paymentToken | missing | [Open](services/bale-kifpool-v1-Kifpool.md#checkchargepermission) |
| `bale.kifpool.v1.Kifpool/CreateKifpool` | nationalId | missing | [Open](services/bale-kifpool-v1-Kifpool.md#createkifpool) |
| `bale.kifpool.v1.Kifpool/CryptoCashOut` | requestId, amount, account, pan, pocketType, isMerchant | missing | [Open](services/bale-kifpool-v1-Kifpool.md#cryptocashout) |
| `bale.kifpool.v1.Kifpool/CryptoInvoice` | token, pageSize, pageNumber | missing | [Open](services/bale-kifpool-v1-Kifpool.md#cryptoinvoice) |
| `bale.kifpool.v1.Kifpool/CryptoPurchase` | amount, srcToken, dstToken, description, terminalId, bornaTrxId | missing | [Open](services/bale-kifpool-v1-Kifpool.md#cryptopurchase) |
| `bale.kifpool.v1.Kifpool/CryptoRefund` | token, amount, approvalCode, trxRefSrc | missing | [Open](services/bale-kifpool-v1-Kifpool.md#cryptorefund) |
| `bale.kifpool.v1.Kifpool/CryptoTransfer` | amount, srcToken, dstToken, description, dstPhoneNo | missing | [Open](services/bale-kifpool-v1-Kifpool.md#cryptotransfer) |
| `bale.kifpool.v1.Kifpool/FeeInquiry` | amount, transactionType, pocketType | missing | [Open](services/bale-kifpool-v1-Kifpool.md#feeinquiry) |
| `bale.kifpool.v1.Kifpool/GetChargePaymentToken` | token, amount, callbackType | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getchargepaymenttoken) |
| `bale.kifpool.v1.Kifpool/GetCredit` | empty | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getcredit) |
| `bale.kifpool.v1.Kifpool/GetCryptoChargePaymentToken` | token, amount, receiverId | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getcryptochargepaymenttoken) |
| `bale.kifpool.v1.Kifpool/GetKifpoolOwner` | walletToken | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getkifpoolowner) |
| `bale.kifpool.v1.Kifpool/GetKifpoolPointBalance` | token | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getkifpoolpointbalance) |
| `bale.kifpool.v1.Kifpool/GetKifpoolPointDetails` | token, count, page | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getkifpoolpointdetails) |
| `bale.kifpool.v1.Kifpool/GetKifpoolPointSummery` | token | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getkifpoolpointsummery) |
| `bale.kifpool.v1.Kifpool/GetKifpoolTransactionPoint` | transactionID, amount | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getkifpooltransactionpoint) |
| `bale.kifpool.v1.Kifpool/GetMyKifpools` | invocationSpot, pocketType | missing | [Open](services/bale-kifpool-v1-Kifpool.md#getmykifpools) |
| `bale.kifpool.v1.Kifpool/Invoice` | token, pageSize, pageNumber | missing | [Open](services/bale-kifpool-v1-Kifpool.md#invoice) |
| `bale.kifpool.v1.Kifpool/PayForMessage` | amount, chargeAmount, message | missing | [Open](services/bale-kifpool-v1-Kifpool.md#payformessage) |
| `bale.kifpool.v1.Kifpool/Purchase` | amount, dstToken, srcToken, description, useCredit, couponId, terminalNo, stan | missing | [Open](services/bale-kifpool-v1-Kifpool.md#purchase) |
| `bale.kifpool.v1.Kifpool/PurchaseMessage` | historyId, amount, description | missing | [Open](services/bale-kifpool-v1-Kifpool.md#purchasemessage) |
| `bale.kifpool.v1.Kifpool/PurchaseMessageWithCharge` | historyId, amount, description, chargeAmount | missing | [Open](services/bale-kifpool-v1-Kifpool.md#purchasemessagewithcharge) |
| `bale.kifpool.v1.Kifpool/PurchaseWithCharge` | amount, dstToken, srcToken, description, chargeAmount, useCredit, couponId, terminalNo, stan | missing | [Open](services/bale-kifpool-v1-Kifpool.md#purchasewithcharge) |
| `bale.kifpool.v1.Kifpool/Transfer` | sourceToken, destinationToken, destinationPhone, destinationUserid, amount, description | missing | [Open](services/bale-kifpool-v1-Kifpool.md#transfer) |
| `bale.kifpool.v1.Kifpool/UpgradeKifpool` | token, nationalId, cardNo, accountNo, remainReferenceNumber | missing | [Open](services/bale-kifpool-v1-Kifpool.md#upgradekifpool) |
| `bale.kifpool.v1.Kifpool/VerifyCashOutKifpool` | token | missing | [Open](services/bale-kifpool-v1-Kifpool.md#verifycashoutkifpool) |
| `bale.kifpool.v1.Kifpool/VerifyPurchaseMessage` | historyId | missing | [Open](services/bale-kifpool-v1-Kifpool.md#verifypurchasemessage) |
| `bale.magazine.v1.Magazine/GetMessageUpvoters` | loadMoreState, message | missing | [Open](services/bale-magazine-v1-Magazine.md#getmessageupvoters) |
| `bale.magazine.v1.Magazine/GetMyUpvotes` | empty | missing | [Open](services/bale-magazine-v1-Magazine.md#getmyupvotes) |
| `bale.magazine.v1.Magazine/GetSimilarPosts` | message, loadMoreState | missing | [Open](services/bale-magazine-v1-Magazine.md#getsimilarposts) |
| `bale.magazine.v1.Magazine/LoadCategories` | empty | missing | [Open](services/bale-magazine-v1-Magazine.md#loadcategories) |
| `bale.magazine.v1.Magazine/LoadCategoryFeedMessages` | categoryId, loadMoreState | missing | [Open](services/bale-magazine-v1-Magazine.md#loadcategoryfeedmessages) |
| `bale.magazine.v1.Magazine/RevokeUpvotedPost` | message, albumId | missing | [Open](services/bale-magazine-v1-Magazine.md#revokeupvotedpost) |
| `bale.magazine.v1.Magazine/SetPostInterest` | message, interest | missing | [Open](services/bale-magazine-v1-Magazine.md#setpostinterest) |
| `bale.magazine.v1.Magazine/UpvotePost` | message, albumId | missing | [Open](services/bale-magazine-v1-Magazine.md#upvotepost) |
| `bale.market.v1.Market/AcceptCampaignMarket` | marketId, isPermanent | missing | [Open](services/bale-market-v1-Market.md#acceptcampaignmarket) |
| `bale.market.v1.Market/AcceptMarketJoinRequest` | marketPeerId, requestId, displayName, categoryId | missing | [Open](services/bale-market-v1-Market.md#acceptmarketjoinrequest) |
| `bale.market.v1.Market/CreateMarketJoinRequest` | marketPeerId, displayName, categoryId | missing | [Open](services/bale-market-v1-Market.md#createmarketjoinrequest) |
| `bale.market.v1.Market/CreateTag` | title, categoryId | missing | [Open](services/bale-market-v1-Market.md#createtag) |
| `bale.market.v1.Market/GetCategoriesList` | categoryId, level, includeSampleMarkets, version | missing | [Open](services/bale-market-v1-Market.md#getcategorieslist) |
| `bale.market.v1.Market/GetCategoryMarkets` | categoryId, version | missing | [Open](services/bale-market-v1-Market.md#getcategorymarkets) |
| `bale.market.v1.Market/GetCategoryProducts` | categoryId, version | missing | [Open](services/bale-market-v1-Market.md#getcategoryproducts) |
| `bale.market.v1.Market/GetIndexedProducts` | startDate, endDate, categoryId | missing | [Open](services/bale-market-v1-Market.md#getindexedproducts) |
| `bale.market.v1.Market/GetMarket` | peerId, nickName | missing | [Open](services/bale-market-v1-Market.md#getmarket) |
| `bale.market.v1.Market/GetMarketJoinRequests` | empty | missing | [Open](services/bale-market-v1-Market.md#getmarketjoinrequests) |
| `bale.market.v1.Market/GetMarketsPendingJoinRequest` | empty | missing | [Open](services/bale-market-v1-Market.md#getmarketspendingjoinrequest) |
| `bale.market.v1.Market/GetNumberOfSales` | peer | missing | [Open](services/bale-market-v1-Market.md#getnumberofsales) |
| `bale.market.v1.Market/GetOnboardingStatus` | empty | missing | [Open](services/bale-market-v1-Market.md#getonboardingstatus) |
| `bale.market.v1.Market/GetPendingCampaignMarkets` | empty | missing | [Open](services/bale-market-v1-Market.md#getpendingcampaignmarkets) |
| `bale.market.v1.Market/GetStores` | version | missing | [Open](services/bale-market-v1-Market.md#getstores) |
| `bale.market.v1.Market/GetTags` | categoryId | missing | [Open](services/bale-market-v1-Market.md#gettags) |
| `bale.market.v1.Market/GetTopMarkets` | ratingType | missing | [Open](services/bale-market-v1-Market.md#gettopmarkets) |
| `bale.market.v1.Market/GetYaldaStores` | version | missing | [Open](services/bale-market-v1-Market.md#getyaldastores) |
| `bale.market.v1.Market/RejectCampaignMarket` | marketId, isPermanent | missing | [Open](services/bale-market-v1-Market.md#rejectcampaignmarket) |
| `bale.market.v1.Market/RejectMarketJoinRequest` | marketPeerId, rejectCause, requestId | missing | [Open](services/bale-market-v1-Market.md#rejectmarketjoinrequest) |
| `bale.market.v1.Market/SetGenericDeepLinks` | unresolved | missing | [Open](services/bale-market-v1-Market.md#setgenericdeeplinks) |
| `bale.market.v1.Market/SetMarketBanners` | unresolved | missing | [Open](services/bale-market-v1-Market.md#setmarketbanners) |
| `bale.market.v1.Market/SetOnboardingData` | gender, isSkipped | missing | [Open](services/bale-market-v1-Market.md#setonboardingdata) |
| `bale.market.v1.Market/SetPopularSearches` | unresolved | missing | [Open](services/bale-market-v1-Market.md#setpopularsearches) |
| `bale.market.v1.Market/SubmitMarketFeedback` | rate, userOpinion, clientVersion | missing | [Open](services/bale-market-v1-Market.md#submitmarketfeedback) |
| `bale.market.v1.Market/UpdateMarketInfo` | peerId, displayName, primaryCategoryId, isBanned, isActive | missing | [Open](services/bale-market-v1-Market.md#updatemarketinfo) |
| `bale.maviz.v1.MavizStream/GetDifference` | unresolved | missing | [Open](services/bale-maviz-v1-MavizStream.md#getdifference) |
| `bale.maviz.v1.MavizStream/SubscribeToThreadUpdates` | peer, threadId | missing | [Open](services/bale-maviz-v1-MavizStream.md#subscribetothreadupdates) |
| `bale.maviz.v1.MavizStream/SubscribeToUpdates` | isMtProto, ignoreGroupUpdates | missing | [Open](services/bale-maviz-v1-MavizStream.md#subscribetoupdates) |
| `bale.maviz.v1.MavizStream/UnsubscribeFromThreadUpdates` | peer, threadId | missing | [Open](services/bale-maviz-v1-MavizStream.md#unsubscribefromthreadupdates) |
| `bale.meet.v1.Meet/AcceptCall` | callId, inviteEnable | missing | [Open](services/bale-meet-v1-Meet.md#acceptcall) |
| `bale.meet.v1.Meet/AnswerCallJoinRequest` | callId, requesterIdentifier, isAllowed | missing | [Open](services/bale-meet-v1-Meet.md#answercalljoinrequest) |
| `bale.meet.v1.Meet/DeleteCallLogs` | callIds, all, invert | missing | [Open](services/bale-meet-v1-Meet.md#deletecalllogs) |
| `bale.meet.v1.Meet/DeleteStream` | streamUser | missing | [Open](services/bale-meet-v1-Meet.md#deletestream) |
| `bale.meet.v1.Meet/DiscardCall` | callId, duration, reason, type | missing | [Open](services/bale-meet-v1-Meet.md#discardcall) |
| `bale.meet.v1.Meet/FinishRtcStatsUpload` | uploadKey | missing | [Open](services/bale-meet-v1-Meet.md#finishrtcstatsupload) |
| `bale.meet.v1.Meet/GenerateCallLink` | isPublic, callId, title | missing | [Open](services/bale-meet-v1-Meet.md#generatecalllink) |
| `bale.meet.v1.Meet/GetCallLinkDetails` | session | missing | [Open](services/bale-meet-v1-Meet.md#getcalllinkdetails) |
| `bale.meet.v1.Meet/GetCallLogs` | pageNumber, pageSize, afterDate, beforeDate | missing | [Open](services/bale-meet-v1-Meet.md#getcalllogs) |
| `bale.meet.v1.Meet/GetCallState` | callId | missing | [Open](services/bale-meet-v1-Meet.md#getcallstate) |
| `bale.meet.v1.Meet/GetGroupCall` | peer | missing | [Open](services/bale-meet-v1-Meet.md#getgroupcall) |
| `bale.meet.v1.Meet/GetOngoingCalls` | pageNumber, pageSize | missing | [Open](services/bale-meet-v1-Meet.md#getongoingcalls) |
| `bale.meet.v1.Meet/GetWssURL` | callId | missing | [Open](services/bale-meet-v1-Meet.md#getwssurl) |
| `bale.meet.v1.Meet/InviteToCall` | callId | missing | [Open](services/bale-meet-v1-Meet.md#invitetocall) |
| `bale.meet.v1.Meet/JoinGroupCall` | callId, name | missing | [Open](services/bale-meet-v1-Meet.md#joingroupcall) |
| `bale.meet.v1.Meet/LeaveGroupCall` | callId, end | missing | [Open](services/bale-meet-v1-Meet.md#leavegroupcall) |
| `bale.meet.v1.Meet/MuteParticipant` | callId, identity, trackId, revokePublishPermission | missing | [Open](services/bale-meet-v1-Meet.md#muteparticipant) |
| `bale.meet.v1.Meet/ReceiveCall` | callId | missing | [Open](services/bale-meet-v1-Meet.md#receivecall) |
| `bale.meet.v1.Meet/RemoveParticipant` | callId, identity, blockFromCall | missing | [Open](services/bale-meet-v1-Meet.md#removeparticipant) |
| `bale.meet.v1.Meet/SendCallReaction` | callId, reaction | missing | [Open](services/bale-meet-v1-Meet.md#sendcallreaction) |
| `bale.meet.v1.Meet/SetLinkTitle` | title, callId, linkUrl | missing | [Open](services/bale-meet-v1-Meet.md#setlinktitle) |
| `bale.meet.v1.Meet/StartCall` | peer, rid, video | missing | [Open](services/bale-meet-v1-Meet.md#startcall) |
| `bale.meet.v1.Meet/StartGroupCall` | peer, randomId, video, mode | missing | [Open](services/bale-meet-v1-Meet.md#startgroupcall) |
| `bale.meet.v1.Meet/StartRecording` | callId, layout, quality | missing | [Open](services/bale-meet-v1-Meet.md#startrecording) |
| `bale.meet.v1.Meet/StartRtcStatsUpload` | session | missing | [Open](services/bale-meet-v1-Meet.md#startrtcstatsupload) |
| `bale.meet.v1.Meet/StartStream` | streamUser, url, rtmpServer | missing | [Open](services/bale-meet-v1-Meet.md#startstream) |
| `bale.meet.v1.Meet/StopRecording` | callId | missing | [Open](services/bale-meet-v1-Meet.md#stoprecording) |
| `bale.meet.v1.Meet/SubmitCallFeedback` | callId, rate, userOpinion, client, clientVersion, isStream | missing | [Open](services/bale-meet-v1-Meet.md#submitcallfeedback) |
| `bale.meet.v1.Meet/TakeCallAction` | callId, lowerHand, raiseHand | missing | [Open](services/bale-meet-v1-Meet.md#takecallaction) |
| `bale.meet.v1.Meet/UpdateLayout` | callId, requestedLayout | missing | [Open](services/bale-meet-v1-Meet.md#updatelayout) |
| `bale.message_stream.v1.MessageStream/CancelMessageStream` | exPeer, messageId | missing | [Open](services/bale-message_stream-v1-MessageStream.md#cancelmessagestream) |
| `bale.message_stream.v1.MessageStream/ReceiveMessageStream` | exPeer, messageId, fromChunkId | missing | [Open](services/bale-message_stream-v1-MessageStream.md#receivemessagestream) |
| `bale.messaging.v2.Messaging/ArchiveDialogs` | exPeers | missing | [Open](services/bale-messaging-v2-Messaging.md#archivedialogs) |
| `bale.messaging.v2.Messaging/ClearChat` | peer | missing | [Open](services/bale-messaging-v2-Messaging.md#clearchat) |
| `bale.messaging.v2.Messaging/ClearTopic` | exPeer, topicId | missing | [Open](services/bale-messaging-v2-Messaging.md#cleartopic) |
| `bale.messaging.v2.Messaging/CreateReservedFolder` | folderId | missing | [Open](services/bale-messaging-v2-Messaging.md#createreservedfolder) |
| `bale.messaging.v2.Messaging/CreateThread` | peer, date, randomId, title | missing | [Open](services/bale-messaging-v2-Messaging.md#createthread) |
| `bale.messaging.v2.Messaging/CreateTopic` | exPeer, title, rid, emoji | missing | [Open](services/bale-messaging-v2-Messaging.md#createtopic) |
| `bale.messaging.v2.Messaging/DeleteChat` | peer | missing | [Open](services/bale-messaging-v2-Messaging.md#deletechat) |
| `bale.messaging.v2.Messaging/DeleteFolder` | folderId | missing | [Open](services/bale-messaging-v2-Messaging.md#deletefolder) |
| `bale.messaging.v2.Messaging/DeleteMessage` | peer, rids, dates, justMine | implemented | [Open](services/bale-messaging-v2-Messaging.md#deletemessage) |
| `bale.messaging.v2.Messaging/DeleteTopic` | exPeer, topicId | missing | [Open](services/bale-messaging-v2-Messaging.md#deletetopic) |
| `bale.messaging.v2.Messaging/EditFolder` | folderId, name, deletedPeers | missing | [Open](services/bale-messaging-v2-Messaging.md#editfolder) |
| `bale.messaging.v2.Messaging/EditTopic` | exPeer, topicId, title, emoji, state, rid | missing | [Open](services/bale-messaging-v2-Messaging.md#edittopic) |
| `bale.messaging.v2.Messaging/FetchProtectedMessage` | peer, messageId | missing | [Open](services/bale-messaging-v2-Messaging.md#fetchprotectedmessage) |
| `bale.messaging.v2.Messaging/ForwardMessages` | peer, rid, forwardedMessages, groupedId, hideSender, threadId | missing | [Open](services/bale-messaging-v2-Messaging.md#forwardmessages) |
| `bale.messaging.v2.Messaging/GetDiscussionMessage` | peer, messageId | missing | [Open](services/bale-messaging-v2-Messaging.md#getdiscussionmessage) |
| `bale.messaging.v2.Messaging/GetMessagesRepliesInfo` | peer | missing | [Open](services/bale-messaging-v2-Messaging.md#getmessagesrepliesinfo) |
| `bale.messaging.v2.Messaging/GetTopicByID` | exPeer, topicId | missing | [Open](services/bale-messaging-v2-Messaging.md#gettopicbyid) |
| `bale.messaging.v2.Messaging/GetTopics` | exPeer, minDate, limit | missing | [Open](services/bale-messaging-v2-Messaging.md#gettopics) |
| `bale.messaging.v2.Messaging/LoadDialogs` | minDate, limit, dialogType, excludePinnedDialogs, archiveFilter | implemented | [Open](services/bale-messaging-v2-Messaging.md#loaddialogs) |
| `bale.messaging.v2.Messaging/LoadFolderDialogs` | minDate, limit, folderId, archiveFilter | missing | [Open](services/bale-messaging-v2-Messaging.md#loadfolderdialogs) |
| `bale.messaging.v2.Messaging/LoadFolders` | includeMutedUnreadPeers, isNewUser | missing | [Open](services/bale-messaging-v2-Messaging.md#loadfolders) |
| `bale.messaging.v2.Messaging/LoadGroupedDialogs` | archiveFilter | missing | [Open](services/bale-messaging-v2-Messaging.md#loadgroupeddialogs) |
| `bale.messaging.v2.Messaging/LoadHistory` | peer, date, loadMode, limit | implemented | [Open](services/bale-messaging-v2-Messaging.md#loadhistory) |
| `bale.messaging.v2.Messaging/LoadPeerDialogs` | peers | missing | [Open](services/bale-messaging-v2-Messaging.md#loadpeerdialogs) |
| `bale.messaging.v2.Messaging/LoadPeers` | empty | missing | [Open](services/bale-messaging-v2-Messaging.md#loadpeers) |
| `bale.messaging.v2.Messaging/LoadPinnedMessages` | peer | missing | [Open](services/bale-messaging-v2-Messaging.md#loadpinnedmessages) |
| `bale.messaging.v2.Messaging/LoadReplies` | peer, threadId, date, loadMode, limit | missing | [Open](services/bale-messaging-v2-Messaging.md#loadreplies) |
| `bale.messaging.v2.Messaging/MarkDialogsAsRead` | peers | missing | [Open](services/bale-messaging-v2-Messaging.md#markdialogsasread) |
| `bale.messaging.v2.Messaging/MarkDialogsAsUnread` | peers | missing | [Open](services/bale-messaging-v2-Messaging.md#markdialogsasunread) |
| `bale.messaging.v2.Messaging/MentionRead` | peer, messageId | missing | [Open](services/bale-messaging-v2-Messaging.md#mentionread) |
| `bale.messaging.v2.Messaging/MessageRead` | peer, date, exPeer | implemented | [Open](services/bale-messaging-v2-Messaging.md#messageread) |
| `bale.messaging.v2.Messaging/MessageReceived` | peer, date | missing | [Open](services/bale-messaging-v2-Messaging.md#messagereceived) |
| `bale.messaging.v2.Messaging/PinDialogs` | peers, folderId | missing | [Open](services/bale-messaging-v2-Messaging.md#pindialogs) |
| `bale.messaging.v2.Messaging/PinMessage` | peer, messageId, justMine | missing | [Open](services/bale-messaging-v2-Messaging.md#pinmessage) |
| `bale.messaging.v2.Messaging/PinTopics` | exPeer | missing | [Open](services/bale-messaging-v2-Messaging.md#pintopics) |
| `bale.messaging.v2.Messaging/ReorderFolders` | unresolved | missing | [Open](services/bale-messaging-v2-Messaging.md#reorderfolders) |
| `bale.messaging.v2.Messaging/ReorderPinnedDialogs` | peers, folderId | missing | [Open](services/bale-messaging-v2-Messaging.md#reorderpinneddialogs) |
| `bale.messaging.v2.Messaging/ReorderPinnedTopics` | exPeer | missing | [Open](services/bale-messaging-v2-Messaging.md#reorderpinnedtopics) |
| `bale.messaging.v2.Messaging/SendMessage` | peer, rid, message, isOnlyForUser, quotedMessageReference, exPeer, isSilent, threadId | implemented | [Open](services/bale-messaging-v2-Messaging.md#sendmessage) |
| `bale.messaging.v2.Messaging/SendMultiMediaMessage` | peer, repliedMessage, groupedId, threadId | missing | [Open](services/bale-messaging-v2-Messaging.md#sendmultimediamessage) |
| `bale.messaging.v2.Messaging/SetTopicsView` | exPeer, topicsView | missing | [Open](services/bale-messaging-v2-Messaging.md#settopicsview) |
| `bale.messaging.v2.Messaging/UnArchiveDialogs` | exPeers | missing | [Open](services/bale-messaging-v2-Messaging.md#unarchivedialogs) |
| `bale.messaging.v2.Messaging/UnPinMessages` | peer, all | missing | [Open](services/bale-messaging-v2-Messaging.md#unpinmessages) |
| `bale.messaging.v2.Messaging/UnpinDialogs` | peers, folderId | missing | [Open](services/bale-messaging-v2-Messaging.md#unpindialogs) |
| `bale.messaging.v2.Messaging/UnpinTopics` | exPeer | missing | [Open](services/bale-messaging-v2-Messaging.md#unpintopics) |
| `bale.messaging.v2.Messaging/UpdateMessage` | peer, rid, updatedMessage | implemented | [Open](services/bale-messaging-v2-Messaging.md#updatemessage) |
| `bale.microbanki.v1.MicroBanki/GetBamServiceToken` | service | missing | [Open](services/bale-microbanki-v1-MicroBanki.md#getbamservicetoken) |
| `bale.microbanki.v1.MicroBanki/GetMoneyRequestDetails` | message | missing | [Open](services/bale-microbanki-v1-MicroBanki.md#getmoneyrequestdetails) |
| `bale.microbanki.v1.MicroBanki/GetMoneyRequestPaymentList` | message, loadMoreState | missing | [Open](services/bale-microbanki-v1-MicroBanki.md#getmoneyrequestpaymentlist) |
| `bale.organizations.v1.Organizations/GetUserOrganizationInfo` | empty | missing | [Open](services/bale-organizations-v1-Organizations.md#getuserorganizationinfo) |
| `bale.organizations.v1.Organizations/GetUserOrganizationalContacts` | empty | missing | [Open](services/bale-organizations-v1-Organizations.md#getuserorganizationalcontacts) |
| `bale.pfm.v1.Pfm/AddDetailToTransaction` | id, detail | missing | [Open](services/bale-pfm-v1-Pfm.md#adddetailtotransaction) |
| `bale.pfm.v1.Pfm/AddTransactionTags` | id | missing | [Open](services/bale-pfm-v1-Pfm.md#addtransactiontags) |
| `bale.pfm.v1.Pfm/AddUserTags` | tags | missing | [Open](services/bale-pfm-v1-Pfm.md#addusertags) |
| `bale.pfm.v1.Pfm/FilterTaggedTransactions` | ids | missing | [Open](services/bale-pfm-v1-Pfm.md#filtertaggedtransactions) |
| `bale.pfm.v1.Pfm/GetSubTransactions` | transactionId | missing | [Open](services/bale-pfm-v1-Pfm.md#getsubtransactions) |
| `bale.pfm.v1.Pfm/GetTransactionTags` | id | missing | [Open](services/bale-pfm-v1-Pfm.md#gettransactiontags) |
| `bale.pfm.v1.Pfm/GetUserAccounts` | empty | missing | [Open](services/bale-pfm-v1-Pfm.md#getuseraccounts) |
| `bale.pfm.v1.Pfm/GetUserTags` | getUserTagType | missing | [Open](services/bale-pfm-v1-Pfm.md#getusertags) |
| `bale.pfm.v1.Pfm/LoadTransactions` | accountNumber, startDate, endDate, transactionType, limit, loadMoreState, loadMode, userTagType | missing | [Open](services/bale-pfm-v1-Pfm.md#loadtransactions) |
| `bale.pfm.v1.Pfm/LoadTransactionsByIDs` | transactionIds | missing | [Open](services/bale-pfm-v1-Pfm.md#loadtransactionsbyids) |
| `bale.pfm.v1.Pfm/RemoveTransaction` | transactionIds | missing | [Open](services/bale-pfm-v1-Pfm.md#removetransaction) |
| `bale.pfm.v1.Pfm/RemoveTransactionTags` | id | missing | [Open](services/bale-pfm-v1-Pfm.md#removetransactiontags) |
| `bale.pfm.v1.Pfm/RemoveUserTags` | tags | missing | [Open](services/bale-pfm-v1-Pfm.md#removeusertags) |
| `bale.pfm.v1.Pfm/ReviveTransaction` | transactionId | missing | [Open](services/bale-pfm-v1-Pfm.md#revivetransaction) |
| `bale.pishvaz.v1.Pishvaz/GetMarketingToolsConfig` | empty | missing | [Open](services/bale-pishvaz-v1-Pishvaz.md#getmarketingtoolsconfig) |
| `bale.pishvaz.v1.Pishvaz/GetOnboardingPageData` | empty | missing | [Open](services/bale-pishvaz-v1-Pishvaz.md#getonboardingpagedata) |
| `bale.pishvaz.v1.Pishvaz/SetMarketingToolAction` | id, actionType | missing | [Open](services/bale-pishvaz-v1-Pishvaz.md#setmarketingtoolaction) |
| `bale.poll.v1.Poll/ClosePoll` | pollId | missing | [Open](services/bale-poll-v1-Poll.md#closepoll) |
| `bale.poll.v1.Poll/CreatePoll` | pollMessage, createAt, expeer | missing | [Open](services/bale-poll-v1-Poll.md#createpoll) |
| `bale.poll.v1.Poll/GetFullPollResult` | pollId | missing | [Open](services/bale-poll-v1-Poll.md#getfullpollresult) |
| `bale.poll.v1.Poll/GetPollResults` | unresolved | missing | [Open](services/bale-poll-v1-Poll.md#getpollresults) |
| `bale.poll.v1.Poll/Vote` | pollId, isRetract, voteAt | missing | [Open](services/bale-poll-v1-Poll.md#vote) |
| `bale.presence.v1.Presence/GetContactsPresences` | limit | missing | [Open](services/bale-presence-v1-Presence.md#getcontactspresences) |
| `bale.presence.v1.Presence/GetGroupMembersPresences` | peer | missing | [Open](services/bale-presence-v1-Presence.md#getgroupmemberspresences) |
| `bale.presence.v1.Presence/GetGroupOnlineCount` | peer | missing | [Open](services/bale-presence-v1-Presence.md#getgrouponlinecount) |
| `bale.presence.v1.Presence/GetUsersPresence` | doSubscribe | missing | [Open](services/bale-presence-v1-Presence.md#getuserspresence) |
| `bale.presence.v1.Presence/SetOnline` | isOnline, timeout, deviceType, deviceCategory | implemented | [Open](services/bale-presence-v1-Presence.md#setonline) |
| `bale.presence.v1.Presence/StopTyping` | peer, typingType | implemented | [Open](services/bale-presence-v1-Presence.md#stoptyping) |
| `bale.presence.v1.Presence/SubscribeFromGroupOnline` | groups | missing | [Open](services/bale-presence-v1-Presence.md#subscribefromgrouponline) |
| `bale.presence.v1.Presence/SubscribeFromOnline` | users | implemented | [Open](services/bale-presence-v1-Presence.md#subscribefromonline) |
| `bale.presence.v1.Presence/SubscribeToGroupOnline` | groups | missing | [Open](services/bale-presence-v1-Presence.md#subscribetogrouponline) |
| `bale.presence.v1.Presence/SubscribeToOnline` | users | implemented | [Open](services/bale-presence-v1-Presence.md#subscribetoonline) |
| `bale.presence.v1.Presence/Typing` | peer, typingType | implemented | [Open](services/bale-presence-v1-Presence.md#typing) |
| `bale.ramz.v1.Ramz/CheckPassword` | password, servicesType | missing | [Open](services/bale-ramz-v1-Ramz.md#checkpassword) |
| `bale.ramz.v1.Ramz/CheckPasswordSet` | empty | missing | [Open](services/bale-ramz-v1-Ramz.md#checkpasswordset) |
| `bale.ramz.v1.Ramz/DeletePassword` | otp | missing | [Open](services/bale-ramz-v1-Ramz.md#deletepassword) |
| `bale.ramz.v1.Ramz/ForgetPassword` | empty | missing | [Open](services/bale-ramz-v1-Ramz.md#forgetpassword) |
| `bale.ramz.v1.Ramz/SendOTP` | empty | missing | [Open](services/bale-ramz-v1-Ramz.md#sendotp) |
| `bale.ramz.v1.Ramz/SetPassword` | password | missing | [Open](services/bale-ramz-v1-Ramz.md#setpassword) |
| `bale.recommender.v1.Recommender/GetChannelRecommendations` | empty | missing | [Open](services/bale-recommender-v1-Recommender.md#getchannelrecommendations) |
| `bale.recommender.v1.Recommender/GetGroupsRecommendation` | source | missing | [Open](services/bale-recommender-v1-Recommender.md#getgroupsrecommendation) |
| `bale.recommender.v1.Recommender/GetRelatedChannels` | exPeer | missing | [Open](services/bale-recommender-v1-Recommender.md#getrelatedchannels) |
| `bale.recommender.v1.Recommender/GetRelatedGroups` | exPeer | missing | [Open](services/bale-recommender-v1-Recommender.md#getrelatedgroups) |
| `bale.report.v1.Report/ReportDismiss` | exPeer | missing | [Open](services/bale-report-v1-Report.md#reportdismiss) |
| `bale.report.v1.Report/ReportInappropriateContent` | report | missing | [Open](services/bale-report-v1-Report.md#reportinappropriatecontent) |
| `bale.sap.v1.Sap/AddDestinationCards` | unresolved | missing | [Open](services/bale-sap-v1-Sap.md#adddestinationcards) |
| `bale.sap.v1.Sap/AddNewCards` | unresolved | missing | [Open](services/bale-sap-v1-Sap.md#addnewcards) |
| `bale.sap.v1.Sap/DeliverOtp` | cardId, destinationPan, amount, accessAddress, approvalCode | missing | [Open](services/bale-sap-v1-Sap.md#deliverotp) |
| `bale.sap.v1.Sap/EditCardExpirationDate` | cardId | missing | [Open](services/bale-sap-v1-Sap.md#editcardexpirationdate) |
| `bale.sap.v1.Sap/EnrollNewCard` | origin | missing | [Open](services/bale-sap-v1-Sap.md#enrollnewcard) |
| `bale.sap.v1.Sap/GetCards` | empty | missing | [Open](services/bale-sap-v1-Sap.md#getcards) |
| `bale.sap.v1.Sap/GetDefaultCard` | empty | missing | [Open](services/bale-sap-v1-Sap.md#getdefaultcard) |
| `bale.sap.v1.Sap/GetDestinationCardInfo` | cardId, destinationPan, amount, sourceAddress, localize, targetUserId, messageData | missing | [Open](services/bale-sap-v1-Sap.md#getdestinationcardinfo) |
| `bale.sap.v1.Sap/GetDestinationCards` | empty | missing | [Open](services/bale-sap-v1-Sap.md#getdestinationcards) |
| `bale.sap.v1.Sap/ReactivateApp` | empty | missing | [Open](services/bale-sap-v1-Sap.md#reactivateapp) |
| `bale.sap.v1.Sap/RemoveCard` | cardId | missing | [Open](services/bale-sap-v1-Sap.md#removecard) |
| `bale.sap.v1.Sap/RemoveDefaultCard` | empty | missing | [Open](services/bale-sap-v1-Sap.md#removedefaultcard) |
| `bale.sap.v1.Sap/RemoveDestinationCards` | unresolved | missing | [Open](services/bale-sap-v1-Sap.md#removedestinationcards) |
| `bale.sap.v1.Sap/SetDefaultCard` | cardId | missing | [Open](services/bale-sap-v1-Sap.md#setdefaultcard) |
| `bale.sap.v1.Sap/TransferMoneyByCard` | cardId, transferCode, destinationPan, amount, pin, cvv2, expiryDate, sourceAddress, localize, approvalCode, encryptedTransferInfo, messageData, targetUserId, description, ramzToken | missing | [Open](services/bale-sap-v1-Sap.md#transfermoneybycard) |
| `bale.schedule.v1.Scheduler/ExecuteTaskNow` | taskID | missing | [Open](services/bale-schedule-v1-Scheduler.md#executetasknow) |
| `bale.schedule.v1.Scheduler/ListTasks` | exPeer, type, status | missing | [Open](services/bale-schedule-v1-Scheduler.md#listtasks) |
| `bale.schedule.v1.Scheduler/PeersWithScheduleTask` | empty | missing | [Open](services/bale-schedule-v1-Scheduler.md#peerswithscheduletask) |
| `bale.schedule.v1.Scheduler/ReScheduleTask` | taskID, payload | missing | [Open](services/bale-schedule-v1-Scheduler.md#rescheduletask) |
| `bale.schedule.v1.Scheduler/ScheduleTask` | exPeer, payload | missing | [Open](services/bale-schedule-v1-Scheduler.md#scheduletask) |
| `bale.schedule.v1.Scheduler/UnScheduleTask` | unresolved | missing | [Open](services/bale-schedule-v1-Scheduler.md#unscheduletask) |
| `bale.search.v1.Search/GetChannelTopHashtags` | peer | missing | [Open](services/bale-search-v1-Search.md#getchanneltophashtags) |
| `bale.search.v1.Search/RecommendPeer` | exPeerType | missing | [Open](services/bale-search-v1-Search.md#recommendpeer) |
| `bale.search.v1.Search/SearchContent` | query, contentType, loadMoreState | missing | [Open](services/bale-search-v1-Search.md#searchcontent) |
| `bale.search.v1.Search/SearchDialog` | query | missing | [Open](services/bale-search-v1-Search.md#searchdialog) |
| `bale.search.v1.Search/SearchMarket` | query, withCategory, loadMoreState | missing | [Open](services/bale-search-v1-Search.md#searchmarket) |
| `bale.search.v1.Search/SearchMarketPopular` | empty | missing | [Open](services/bale-search-v1-Search.md#searchmarketpopular) |
| `bale.search.v1.Search/SearchMedia` | query, date, loadMode | missing | [Open](services/bale-search-v1-Search.md#searchmedia) |
| `bale.search.v1.Search/SearchMembers` | query, exPeer, loadMoreState | missing | [Open](services/bale-search-v1-Search.md#searchmembers) |
| `bale.search.v1.Search/SearchMessageMore` | loadMoreState, query | missing | [Open](services/bale-search-v1-Search.md#searchmessagemore) |
| `bale.search.v1.Search/SearchMessages` | query | missing | [Open](services/bale-search-v1-Search.md#searchmessages) |
| `bale.search.v1.Search/SearchPeer` | query | missing | [Open](services/bale-search-v1-Search.md#searchpeer) |
| `bale.search.v1.Search/SearchProduct` | query, loadMoreState | missing | [Open](services/bale-search-v1-Search.md#searchproduct) |
| `bale.search.v1.Search/SearchPublicContent` | query, contentType, loadMoreState | missing | [Open](services/bale-search-v1-Search.md#searchpubliccontent) |
| `bale.search.v1.Search/UpdateSearchContentClick` | messageId, searchTab | missing | [Open](services/bale-search-v1-Search.md#updatesearchcontentclick) |
| `bale.shared_media.v1.SharedMediaService/GetActiveSharedMedia` | exPeer | missing | [Open](services/bale-shared_media-v1-SharedMediaService.md#getactivesharedmedia) |
| `bale.shared_media.v1.SharedMediaService/LoadMedia` | exPeer, date, contentType, loadMode, minimumResults | missing | [Open](services/bale-shared_media-v1-SharedMediaService.md#loadmedia) |
| `bale.story.v1.Story/AddBotStory` | exPeer, expirationType | missing | [Open](services/bale-story-v1-Story.md#addbotstory) |
| `bale.story.v1.Story/AddChannelStory` | exPeer, hasReply, expirationType | missing | [Open](services/bale-story-v1-Story.md#addchannelstory) |
| `bale.story.v1.Story/AddStory` | expirationType, exceptionType | missing | [Open](services/bale-story-v1-Story.md#addstory) |
| `bale.story.v1.Story/CanAddBotStory` | botUserId | missing | [Open](services/bale-story-v1-Story.md#canaddbotstory) |
| `bale.story.v1.Story/CheckLinkValidity` | exPeer, link | missing | [Open](services/bale-story-v1-Story.md#checklinkvalidity) |
| `bale.story.v1.Story/GetAllStories` | optimization | missing | [Open](services/bale-story-v1-Story.md#getallstories) |
| `bale.story.v1.Story/GetBotStories` | empty | missing | [Open](services/bale-story-v1-Story.md#getbotstories) |
| `bale.story.v1.Story/GetChannelStories` | empty | missing | [Open](services/bale-story-v1-Story.md#getchannelstories) |
| `bale.story.v1.Story/GetDefaultStoryBackgrounds` | empty | missing | [Open](services/bale-story-v1-Story.md#getdefaultstorybackgrounds) |
| `bale.story.v1.Story/GetMostPopularStories` | getSpecialStories, optimization | missing | [Open](services/bale-story-v1-Story.md#getmostpopularstories) |
| `bale.story.v1.Story/GetStories` | getUnmutual | missing | [Open](services/bale-story-v1-Story.md#getstories) |
| `bale.story.v1.Story/GetStoriesByList` | exPeers | missing | [Open](services/bale-story-v1-Story.md#getstoriesbylist) |
| `bale.story.v1.Story/GetStoryById` | storyId | missing | [Open](services/bale-story-v1-Story.md#getstorybyid) |
| `bale.story.v1.Story/GetStoryReactionEmojis` | empty | missing | [Open](services/bale-story-v1-Story.md#getstoryreactionemojis) |
| `bale.story.v1.Story/GetStoryWidgets` | storyId | missing | [Open](services/bale-story-v1-Story.md#getstorywidgets) |
| `bale.story.v1.Story/GetUserPrivacyConfig` | empty | missing | [Open](services/bale-story-v1-Story.md#getuserprivacyconfig) |
| `bale.story.v1.Story/GetUserStoryConfig` | exPeer | missing | [Open](services/bale-story-v1-Story.md#getuserstoryconfig) |
| `bale.story.v1.Story/GetViewers` | storyId | missing | [Open](services/bale-story-v1-Story.md#getviewers) |
| `bale.story.v1.Story/GetViewersCount` | storyId | missing | [Open](services/bale-story-v1-Story.md#getviewerscount) |
| `bale.story.v1.Story/ReactToStory` | storyId, reaction, type, reactionType, reactionText | missing | [Open](services/bale-story-v1-Story.md#reacttostory) |
| `bale.story.v1.Story/RemoveStory` | storyId | missing | [Open](services/bale-story-v1-Story.md#removestory) |
| `bale.story.v1.Story/SetUserPrivacyConfig` | unresolved | missing | [Open](services/bale-story-v1-Story.md#setuserprivacyconfig) |
| `bale.story.v1.Story/SetUserStoryConfig` | setType, exPeer | missing | [Open](services/bale-story-v1-Story.md#setuserstoryconfig) |
| `bale.timche.v1.Timche/AskBotReviewCallback` | botId, payload | missing | [Open](services/bale-timche-v1-Timche.md#askbotreviewcallback) |
| `bale.timche.v1.Timche/GetBotPage` | botId | missing | [Open](services/bale-timche-v1-Timche.md#getbotpage) |
| `bale.timche.v1.Timche/GetHomePage` | empty | missing | [Open](services/bale-timche-v1-Timche.md#gethomepage) |
| `bale.timche.v1.Timche/GetSectionPage` | sectionId | missing | [Open](services/bale-timche-v1-Timche.md#getsectionpage) |
| `bale.timche.v1.Timche/SubmitReview` | botId, rating, comment, payload, origin, language | missing | [Open](services/bale-timche-v1-Timche.md#submitreview) |
| `bale.tldr.v1.TLDR/GetLinkPreview` | url | missing | [Open](services/bale-tldr-v1-TLDR.md#getlinkpreview) |
| `bale.tldr.v1.TLDR/GetLinkSummary` | url | missing | [Open](services/bale-tldr-v1-TLDR.md#getlinksummary) |
| `bale.top_peer.v1.TopPeer/GetTopPeer` | empty | missing | [Open](services/bale-top_peer-v1-TopPeer.md#gettoppeer) |
| `bale.top_peer.v1.TopPeer/RemovePeer` | peer | missing | [Open](services/bale-top_peer-v1-TopPeer.md#removepeer) |
| `bale.turing.v1.AI/GetTranscript` | voice, outPeer, messageId | implemented | [Open](services/bale-turing-v1-AI.md#gettranscript) |
| `bale.turing.v1.AI/SendEvent` | unresolved | missing | [Open](services/bale-turing-v1-AI.md#sendevent) |
| `bale.users.v1.Users/AddCard` | bankCode | missing | [Open](services/bale-users-v1-Users.md#addcard) |
| `bale.users.v1.Users/AddContact` | uid, accessHash | implemented | [Open](services/bale-users-v1-Users.md#addcontact) |
| `bale.users.v1.Users/BlockUser` | peer | missing | [Open](services/bale-users-v1-Users.md#blockuser) |
| `bale.users.v1.Users/ChangeDefaultCardNumber` | defaultCardNumber | missing | [Open](services/bale-users-v1-Users.md#changedefaultcardnumber) |
| `bale.users.v1.Users/ChangePhoneNumber` | phoneNumber | missing | [Open](services/bale-users-v1-Users.md#changephonenumber) |
| `bale.users.v1.Users/CheckNickName` | nickname | missing | [Open](services/bale-users-v1-Users.md#checknickname) |
| `bale.users.v1.Users/ConfirmPhoneNumber` | code | missing | [Open](services/bale-users-v1-Users.md#confirmphonenumber) |
| `bale.users.v1.Users/EditAbout` | about | missing | [Open](services/bale-users-v1-Users.md#editabout) |
| `bale.users.v1.Users/EditAvatar` | fileLocation | missing | [Open](services/bale-users-v1-Users.md#editavatar) |
| `bale.users.v1.Users/EditBirthDate` | date | missing | [Open](services/bale-users-v1-Users.md#editbirthdate) |
| `bale.users.v1.Users/EditMyPreferredLanguages` | unresolved | missing | [Open](services/bale-users-v1-Users.md#editmypreferredlanguages) |
| `bale.users.v1.Users/EditMyTimeZone` | tz | missing | [Open](services/bale-users-v1-Users.md#editmytimezone) |
| `bale.users.v1.Users/EditName` | name | missing | [Open](services/bale-users-v1-Users.md#editname) |
| `bale.users.v1.Users/EditNickName` | nickname | missing | [Open](services/bale-users-v1-Users.md#editnickname) |
| `bale.users.v1.Users/EditSex` | sex | missing | [Open](services/bale-users-v1-Users.md#editsex) |
| `bale.users.v1.Users/EditUserLocalName` | uid, accessHash, name | missing | [Open](services/bale-users-v1-Users.md#edituserlocalname) |
| `bale.users.v1.Users/GetContacts` | contactsHash | implemented | [Open](services/bale-users-v1-Users.md#getcontacts) |
| `bale.users.v1.Users/GetFullUser` | peer | implemented | [Open](services/bale-users-v1-Users.md#getfulluser) |
| `bale.users.v1.Users/GetUserFullPrivacy` | userId | missing | [Open](services/bale-users-v1-Users.md#getuserfullprivacy) |
| `bale.users.v1.Users/GetUserPrivacyStatus` | userId, type | missing | [Open](services/bale-users-v1-Users.md#getuserprivacystatus) |
| `bale.users.v1.Users/GetUsersDefaultCardNumber` | unresolved | missing | [Open](services/bale-users-v1-Users.md#getusersdefaultcardnumber) |
| `bale.users.v1.Users/ImportContacts` | phones, optimizations | implemented | [Open](services/bale-users-v1-Users.md#importcontacts) |
| `bale.users.v1.Users/IsNameAllowed` | name | missing | [Open](services/bale-users-v1-Users.md#isnameallowed) |
| `bale.users.v1.Users/LoadAvatars` | peer | missing | [Open](services/bale-users-v1-Users.md#loadavatars) |
| `bale.users.v1.Users/LoadBlockedUsers` | empty | missing | [Open](services/bale-users-v1-Users.md#loadblockedusers) |
| `bale.users.v1.Users/LoadFullUsers` | userPeers | missing | [Open](services/bale-users-v1-Users.md#loadfullusers) |
| `bale.users.v1.Users/LoadFullUsersSequentially` | userPeers | missing | [Open](services/bale-users-v1-Users.md#loadfulluserssequentially) |
| `bale.users.v1.Users/LoadUsers` | peers | implemented | [Open](services/bale-users-v1-Users.md#loadusers) |
| `bale.users.v1.Users/NotifyAboutDeviceInfo` | timeZone | missing | [Open](services/bale-users-v1-Users.md#notifyaboutdeviceinfo) |
| `bale.users.v1.Users/RemoveAvatar` | avaterId | missing | [Open](services/bale-users-v1-Users.md#removeavatar) |
| `bale.users.v1.Users/RemoveContact` | uid, accessHash | implemented | [Open](services/bale-users-v1-Users.md#removecontact) |
| `bale.users.v1.Users/RemoveDefaultCardNumber` | empty | missing | [Open](services/bale-users-v1-Users.md#removedefaultcardnumber) |
| `bale.users.v1.Users/ResetContacts` | empty | missing | [Open](services/bale-users-v1-Users.md#resetcontacts) |
| `bale.users.v1.Users/SearchContacts` | request | implemented | [Open](services/bale-users-v1-Users.md#searchcontacts) |
| `bale.users.v1.Users/SetUserPrivacyStatus` | userId, type, status | missing | [Open](services/bale-users-v1-Users.md#setuserprivacystatus) |
| `bale.users.v1.Users/UnblockUser` | peer | missing | [Open](services/bale-users-v1-Users.md#unblockuser) |
| `bale.v1.Configs/EditParameter` | key, value | missing | [Open](services/bale-v1-Configs.md#editparameter) |
| `bale.v1.Configs/GetInAppUpdate` | empty | missing | [Open](services/bale-v1-Configs.md#getinappupdate) |
| `bale.v1.Configs/GetParameters` | empty | missing | [Open](services/bale-v1-Configs.md#getparameters) |
| `bale.v1.Images/AddGif` | gif, thumb, mimeType | missing | [Open](services/bale-v1-Images.md#addgif) |
| `bale.v1.Images/AddStickerCollection` | id, accessHash | missing | [Open](services/bale-v1-Images.md#addstickercollection) |
| `bale.v1.Images/AddStickerPack` | id | missing | [Open](services/bale-v1-Images.md#addstickerpack) |
| `bale.v1.Images/GetSavedGifs` | offset | missing | [Open](services/bale-v1-Images.md#getsavedgifs) |
| `bale.v1.Images/LoadOwnStickers` | offset | missing | [Open](services/bale-v1-Images.md#loadownstickers) |
| `bale.v1.Images/LoadStickerCollection` | id, accessHash | missing | [Open](services/bale-v1-Images.md#loadstickercollection) |
| `bale.v1.Images/LoadStickerWebps` | collectionId, collectionAccessHash, stickerIds | missing | [Open](services/bale-v1-Images.md#loadstickerwebps) |
| `bale.v1.Images/RemoveGif` | gif | missing | [Open](services/bale-v1-Images.md#removegif) |
| `bale.v1.Images/RemoveStickerCollection` | id, accessHash | missing | [Open](services/bale-v1-Images.md#removestickercollection) |
| `bale.v1.Images/RemoveStickerPack` | id | missing | [Open](services/bale-v1-Images.md#removestickerpack) |
| `bale.v1.Images/UseGif` | gif, usedAt | missing | [Open](services/bale-v1-Images.md#usegif) |
| `bale.wallet.v1.Wallet/ActivateWallet` | nationalId, isAutoActivated | missing | [Open](services/bale-wallet-v1-Wallet.md#activatewallet) |
| `bale.wallet.v1.Wallet/CashOutFromWallet` | token, amount | missing | [Open](services/bale-wallet-v1-Wallet.md#cashoutfromwallet) |
| `bale.wallet.v1.Wallet/GetMyWallets` | empty | missing | [Open](services/bale-wallet-v1-Wallet.md#getmywallets) |
| `bale.wallet.v1.Wallet/GetPaymentTokenByCard` | targetWallet, amount, regarding | missing | [Open](services/bale-wallet-v1-Wallet.md#getpaymenttokenbycard) |
| `bale.wallet.v1.Wallet/GetWalletChargeToken` | walletId, amount | missing | [Open](services/bale-wallet-v1-Wallet.md#getwalletchargetoken) |
| `bale.wallet.v1.Wallet/GetWalletContracts` | empty | missing | [Open](services/bale-wallet-v1-Wallet.md#getwalletcontracts) |
| `bale.wallet.v1.Wallet/GetWalletInvoice` | walletId, pageNumber | missing | [Open](services/bale-wallet-v1-Wallet.md#getwalletinvoice) |
| `bale.wallet.v1.Wallet/PayByWallet` | sourceWallet, targetWallet, amount, currency, regarding | missing | [Open](services/bale-wallet-v1-Wallet.md#paybywallet) |
| `bale.wallet.v1.Wallet/PayMoneyRequestByWallet` | sourceWalletId, msg, amount, regarding | missing | [Open](services/bale-wallet-v1-Wallet.md#paymoneyrequestbywallet) |
| `bale.wallet.v1.Wallet/VerifyCashOut` | walletId, accountNo, nationalId | missing | [Open](services/bale-wallet-v1-Wallet.md#verifycashout) |
| `bale.wallet.v1.Wallet/VerifyPeer` | targetPeer | missing | [Open](services/bale-wallet-v1-Wallet.md#verifypeer) |
| `bale.wallet.v1.Wallet/VerifyQRCode` | targetWalletId | missing | [Open](services/bale-wallet-v1-Wallet.md#verifyqrcode) |