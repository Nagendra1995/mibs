#
# PySNMP MIB module CISCO-VQE-TOOLS-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/cisco/CISCO-VQE-TOOLS-MIB
# Produced by pysmi-1.1.12 at Thu May 28 06:57:30 2026
# On host runnervmg397c platform Linux version 6.17.0-1013-azure by user runner
# Using Python version 3.11.15 (main, Mar  3 2026, 16:10:12) [GCC 13.3.0]
#
Integer, ObjectIdentifier, OctetString = mibBuilder.importSymbols("ASN1", "Integer", "ObjectIdentifier", "OctetString")
NamedValues, = mibBuilder.importSymbols("ASN1-ENUMERATION", "NamedValues")
ValueSizeConstraint, SingleValueConstraint, ConstraintsUnion, ConstraintsIntersection, ValueRangeConstraint = mibBuilder.importSymbols("ASN1-REFINEMENT", "ValueSizeConstraint", "SingleValueConstraint", "ConstraintsUnion", "ConstraintsIntersection", "ValueRangeConstraint")
ciscoMgmt, = mibBuilder.importSymbols("CISCO-SMI", "ciscoMgmt")
NotificationGroup, ObjectGroup, ModuleCompliance = mibBuilder.importSymbols("SNMPv2-CONF", "NotificationGroup", "ObjectGroup", "ModuleCompliance")
Integer32, IpAddress, iso, Bits, TimeTicks, Gauge32, ObjectIdentity, MibIdentifier, Counter64, NotificationType, ModuleIdentity, Unsigned32, Counter32, MibScalar, MibTable, MibTableRow, MibTableColumn = mibBuilder.importSymbols("SNMPv2-SMI", "Integer32", "IpAddress", "iso", "Bits", "TimeTicks", "Gauge32", "ObjectIdentity", "MibIdentifier", "Counter64", "NotificationType", "ModuleIdentity", "Unsigned32", "Counter32", "MibScalar", "MibTable", "MibTableRow", "MibTableColumn")
TextualConvention, DisplayString = mibBuilder.importSymbols("SNMPv2-TC", "TextualConvention", "DisplayString")
ciscoVqeToolsMIB = ModuleIdentity((1, 3, 6, 1, 4, 1, 9, 9, 969))
ciscoVqeToolsMIB.setRevisions(('2009-12-18 13:41',))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    if mibBuilder.loadTexts: ciscoVqeToolsMIB.setRevisionsDescriptions(('Latest version of the MIB',))
if mibBuilder.loadTexts: ciscoVqeToolsMIB.setLastUpdated('200912181341Z')
if mibBuilder.loadTexts: ciscoVqeToolsMIB.setOrganization('Cisco Systems, Inc.')
if mibBuilder.loadTexts: ciscoVqeToolsMIB.setContactInfo('Cisco Systems\n            Customer Service\n\n            Postal: 170 W Tasman Drive\n            San Jose, CA  95134\n            USA\n\n            Tel: +1 800 553-NETS\n\n            E-mail: bxb-iptv-team@cisco.com')
if mibBuilder.loadTexts: ciscoVqeToolsMIB.setDescription('This MIB module defines a set of objects for monitoring the\n        VQE Client Channel Configuration Delivery Server (VCDS) \n        operational status: number of open connections, Real Time\n        Streaming Protocol (RTSP) reqests received and responses \n        sent from the VCDS.\n\n        Visual Quality Experience Tools Server(VQE-Tools) is\n        responsible for the creation, maintenance, and distribution \n        of the channel information containing channel-lineup data.')
ciscoVqeToolsMIBNotifs = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 969, 0))
ciscoVqeToolsMIBObjects = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 969, 1))
ciscoVqeToolsMIBConform = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 969, 2))
cvqtVcdsInfo = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 969, 1, 1))
cvqtNumberOfSessions = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 969, 1, 1, 1), Gauge32()).setUnits('RTSP connections').setMaxAccess("readonly")
if mibBuilder.loadTexts: cvqtNumberOfSessions.setStatus('current')
if mibBuilder.loadTexts: cvqtNumberOfSessions.setDescription('This object indicates the number of open RTSP connections\n        between VCDS and RTSP clients.')
cvqtTotalReceivedRequests = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 969, 1, 1, 2), Counter64()).setUnits('RTSP requests').setMaxAccess("readonly")
if mibBuilder.loadTexts: cvqtTotalReceivedRequests.setStatus('current')
if mibBuilder.loadTexts: cvqtTotalReceivedRequests.setDescription('This object indicates the number of RTSP requests received\n        at VCDS.')
cvqtTotalSentResponses = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 969, 1, 1, 3), Counter64()).setUnits('RTSP responses').setMaxAccess("readonly")
if mibBuilder.loadTexts: cvqtTotalSentResponses.setStatus('current')
if mibBuilder.loadTexts: cvqtTotalSentResponses.setDescription('This object indicates the number of RTSP responses sent\n        from VCDS.')
cvqtRequestRate = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 969, 1, 1, 4), Gauge32()).setUnits('requests per second').setMaxAccess("readonly")
if mibBuilder.loadTexts: cvqtRequestRate.setStatus('current')
if mibBuilder.loadTexts: cvqtRequestRate.setDescription('This object indicates the number of RTSP requests received\n        at VCDS per second.')
cvqtMIBCompliances = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 969, 2, 1))
cvqtMIBGroups = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 969, 2, 2))
cvqtMIBReadOnlyCompliance = ModuleCompliance((1, 3, 6, 1, 4, 1, 9, 9, 969, 2, 1, 1)).setObjects(("CISCO-VQE-TOOLS-MIB", "ciscoVqeToolsVcdsGroup"))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    cvqtMIBReadOnlyCompliance = cvqtMIBReadOnlyCompliance.setStatus('current')
if mibBuilder.loadTexts: cvqtMIBReadOnlyCompliance.setDescription('The compliance statement for entities which implement this MIB.')
ciscoVqeToolsVcdsGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 969, 2, 2, 1)).setObjects(("CISCO-VQE-TOOLS-MIB", "cvqtNumberOfSessions"), ("CISCO-VQE-TOOLS-MIB", "cvqtTotalReceivedRequests"), ("CISCO-VQE-TOOLS-MIB", "cvqtTotalSentResponses"), ("CISCO-VQE-TOOLS-MIB", "cvqtRequestRate"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoVqeToolsVcdsGroup = ciscoVqeToolsVcdsGroup.setStatus('current')
if mibBuilder.loadTexts: ciscoVqeToolsVcdsGroup.setDescription('A collection of objects providing the VCDS stats\n        information.')
mibBuilder.exportSymbols("CISCO-VQE-TOOLS-MIB", cvqtTotalReceivedRequests=cvqtTotalReceivedRequests, ciscoVqeToolsVcdsGroup=ciscoVqeToolsVcdsGroup, ciscoVqeToolsMIBNotifs=ciscoVqeToolsMIBNotifs, ciscoVqeToolsMIBConform=ciscoVqeToolsMIBConform, cvqtMIBCompliances=cvqtMIBCompliances, cvqtNumberOfSessions=cvqtNumberOfSessions, cvqtMIBGroups=cvqtMIBGroups, cvqtTotalSentResponses=cvqtTotalSentResponses, cvqtRequestRate=cvqtRequestRate, cvqtMIBReadOnlyCompliance=cvqtMIBReadOnlyCompliance, PYSNMP_MODULE_ID=ciscoVqeToolsMIB, cvqtVcdsInfo=cvqtVcdsInfo, ciscoVqeToolsMIBObjects=ciscoVqeToolsMIBObjects, ciscoVqeToolsMIB=ciscoVqeToolsMIB)
