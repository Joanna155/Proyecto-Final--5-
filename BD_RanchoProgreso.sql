USE RanchoProgreso;
GO

-- Si la tabla ya existe, asegúrate de que tenga estas columnas:
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('Caballos'))
BEGIN
    CREATE TABLE Caballos (
        id_caballo INT PRIMARY KEY IDENTITY(1,1),
        Ejemplar NVARCHAR(100),
        Edad INT,
        Genero NVARCHAR(20), -- Macho / Hembra
        Raza NVARCHAR(100),
        Peso_kg DECIMAL(10,2),
        Fecha_Registro DATETIME DEFAULT GETDATE()
    );
END

-- Tabla de Trabajadores
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Trabajadores' AND xtype='U')
BEGIN
    CREATE TABLE Trabajadores (
        id_trabajador INT PRIMARY KEY IDENTITY(1,1),
        Nombre NVARCHAR(100),
        Edad INT,
        Genero NVARCHAR(50),
        Turno NVARCHAR(50),
        Fecha_Registro DATETIME DEFAULT GETDATE()
    );
END